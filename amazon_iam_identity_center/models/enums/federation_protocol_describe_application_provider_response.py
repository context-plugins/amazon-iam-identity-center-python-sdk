from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FederationProtocolDescribeApplicationProviderResponse(str, Enum):
    """The protocol used to federate to the application provider."""

    SAML = "SAML"
    OAUTH = "OAUTH"

    __str__ = str.__str__


FederationProtocolDescribeApplicationProviderResponseOrStr: TypeAlias = Annotated[
    FederationProtocolDescribeApplicationProviderResponse | str,
    open_enum_validator(FederationProtocolDescribeApplicationProviderResponse),
]
