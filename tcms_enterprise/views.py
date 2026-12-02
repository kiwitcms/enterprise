# -*- coding: utf-8 -*-
#
# Copyright (c) 2025-2026 Alexander Todorov <atodorov@otb.bg>
#
# Licensed under GNU Affero General Public License v3 or later (AGPLv3+)
# https://www.gnu.org/licenses/agpl-3.0.html

import secrets
from datetime import timedelta
from urllib.parse import urlencode

from django.conf import settings
from django.contrib.auth.decorators import permission_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.db.models import ObjectDoesNotExist
from django.http import HttpResponseForbidden, HttpResponseRedirect, JsonResponse
from django.template.response import TemplateResponse
from django.urls import reverse
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.generic import FormView, ListView
from django.views.generic.base import View

from django_tenants.utils import get_public_schema_name
from oauth2_provider.models import (
    get_access_token_model,
    get_application_model,
    set_token_value,
)
from tcms.kiwi_auth import views
from tcms.rpc.registry import REGISTRY

from tcms_tenants.utils import can_access, tenant_url
from tcms_enterprise.forms import APITokenForm
from tcms_enterprise.mcp_scopes import SCOPES
from tcms_enterprise.mcp_server import MCPServer

mcp_server = MCPServer(REGISTRY)

AccessToken = get_access_token_model()
Application = get_application_model()

API_APPLICATION_PREFIX = "API token for "


class LoginView(
    views.LoginViewWithCustomTemplate
):  # pylint: disable=missing-permission-required
    def get(self, request, *args, **kwargs):
        # reroute all Private Tenant requests through the Login@public.tenant page
        if request.tenant.schema_name != get_public_schema_name():
            public_tenant_url = tenant_url(request, get_public_schema_name()).rstrip(
                "/"
            )
            accounts_login = reverse("tcms-login").lstrip("/")

            original_next = request.GET.get(self.redirect_field_name, "/")
            if not original_next.startswith("/") or original_next.startswith("//"):
                original_next = "/"

            path, _, query = original_next.partition("?")
            next_page = reverse(
                "tcms_tenants:redirect-to",
                args=[request.tenant.schema_name, path.lstrip("/")],
            )
            if query:
                next_page = f"{next_page}?{query}"

            next_param = urlencode({self.redirect_field_name: next_page})
            return HttpResponseRedirect(
                f"{public_tenant_url}/{accounts_login}?{next_param}"
            )

        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        login_destination = self.request.tenant
        next_page = context.get(self.redirect_field_name, "/")
        prefix = "/kiwitcms_tenants/go/to/"
        if next_page.startswith(prefix):
            try:
                next_schema = next_page.removeprefix(prefix).split("/")[0]
                login_destination = login_destination.__class__.objects.get(
                    schema_name=next_schema
                )
            except ObjectDoesNotExist:
                pass

        context["X_Login_Destination_Name"] = login_destination.name
        context["X_Login_Destination_Url"] = tenant_url(
            self.request, login_destination.schema_name
        )

        return context

    def post(self, request, *args, **kwargs):
        if settings.PASSWORD_LOGIN_ENABLED:
            return super().post(request, *args, **kwargs)

        return HttpResponseForbidden()


class PasswordResetDisabled(View):  # pylint: disable=missing-permission-required
    http_method_names = ["get", "post", "head", "options"]

    def dispatch(self, request, *args, **kwargs):
        raise PermissionDenied("Permission denied")


@method_decorator(
    permission_required("attachments.view_attachment", raise_exception=True),
    name="dispatch",
)
class ViewAttachment(views.ViewAttachment):
    def get(self, request, path):
        if not path.startswith(f"tenant/{request.tenant.schema_name}/"):
            raise PermissionDenied

        if not can_access(request.user, request.tenant):
            raise PermissionDenied

        return super().get(request, path)


class OAuthProtectedResource(View):  # pylint: disable=missing-permission-required
    def get(self, request):
        base = f"{request.scheme}://{request.get_host()}"
        return JsonResponse(
            {
                "resource": request.build_absolute_uri(reverse("mcp-endpoint")),
                "authorization_servers": [base],
                "scopes_supported": list(SCOPES.values()),
            }
        )


class APITokenListView(  # pylint: disable=too-many-ancestors,missing-permission-required
    LoginRequiredMixin, ListView
):
    template_name = "tcms_enterprise/api_tokens.html"
    context_object_name = "authorized_tokens"

    def get_queryset(self):
        return (
            AccessToken.objects.filter(
                user=self.request.user,
                application__name__startswith=API_APPLICATION_PREFIX,
            )
            .select_related("application")
            .order_by("-created")
        )


class APITokenCreateView(  # pylint: disable=too-many-ancestors,missing-permission-required
    LoginRequiredMixin, FormView
):
    template_name = "tcms_enterprise/api_token_create.html"
    form_class = APITokenForm

    def form_valid(self, form):
        validity = int(form.cleaned_data["validity"])
        raw_token = secrets.token_urlsafe(48)

        with transaction.atomic():
            application = Application.objects.create(
                name=f"{API_APPLICATION_PREFIX}{self.request.user.username} "
                f"{timezone.now():%Y-%m-%d %H:%M:%S}",
                user=self.request.user,
                client_type=Application.CLIENT_CONFIDENTIAL,
                authorization_grant_type=Application.GRANT_CLIENT_CREDENTIALS,
                client_secret=secrets.token_urlsafe(48),
            )
            access_token = AccessToken(
                user=self.request.user,
                application=application,
                expires=timezone.now() + timedelta(days=validity),
                scope="",
                resource=[self.request.build_absolute_uri("/xml-rpc/")],
            )
            set_token_value(access_token, raw_token)
            access_token.save()

        return TemplateResponse(
            self.request,
            "tcms_enterprise/api_token_created.html",
            {"token": raw_token, "validity": validity},
        )
