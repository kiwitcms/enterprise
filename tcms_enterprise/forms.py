# Copyright (c) 2026 Alexander Todorov <atodorov@otb.bg>
#
# Licensed under GNU Affero General Public License v3 or later (AGPLv3+)
# https://www.gnu.org/licenses/agpl-3.0.html

from django import forms
from django.utils.translation import gettext_lazy as _

API_TOKEN_VALIDITY_CHOICES = (
    (30, _("30 days")),
    (90, _("90 days")),
    (180, _("6 months")),
)


class APITokenForm(forms.Form):
    validity = forms.ChoiceField(
        choices=API_TOKEN_VALIDITY_CHOICES,
        initial=180,
        label=_("Validity"),
    )
