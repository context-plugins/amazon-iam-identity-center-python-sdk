from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FederationProtocol(str, Enum):
    """The protocol that the application provider uses to perform federation."""

    SAML = "SAML"
    OAUTH = "OAUTH"

    __str__ = str.__str__


FederationProtocolOrStr: TypeAlias = Annotated[FederationProtocol | str, open_enum_validator(FederationProtocol)]
