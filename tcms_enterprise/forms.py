# Copyright (c) 2026 Alexander Todorov <atodorov@otb.bg>
#
# Licensed under GNU Affero General Public License v3 or later (AGPLv3+)
# https://www.gnu.org/licenses/agpl-3.0.html

from django import forms
from django.utils.translation import gettext_lazy as _

API_APPLICATION_PREFIX = "API token for "

API_TOKEN_VALIDITY_CHOICES = (
    (7, _("7 days")),
    (30, _("30 days")),
    (60, _("60 days")),
    (90, _("90 days")),
    (180, _("180 days")),
)


class APITokenForm(forms.Form):
    name = forms.CharField(
        label=_("Name"),
        max_length=200,
        widget=forms.TextInput(attrs={"placeholder": _("Token name")}),
    )
    validity = forms.ChoiceField(
        choices=API_TOKEN_VALIDITY_CHOICES,
        initial=180,
        label=_("Validity"),
    )
