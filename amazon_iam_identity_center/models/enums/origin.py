from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Origin(str, Enum):
    """This determines how IAM Identity Center navigates the user to the target application. It can be one of the
    following values: APPLICATION: IAM Identity Center redirects the customer to the configured ApplicationUrl.
    IDENTITY_CENTER: IAM Identity Center uses SAML identity-provider initiated authentication to sign the customer
    directly into a SAML-based application."""

    IDENTITY_CENTER = "IDENTITY_CENTER"
    APPLICATION = "APPLICATION"

    __str__ = str.__str__


OriginOrStr: TypeAlias = Annotated[Origin | str, open_enum_validator(Origin)]
