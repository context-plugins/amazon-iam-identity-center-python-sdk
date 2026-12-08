from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JwksRetrievalOption(str, Enum):
    """The method that the trusted token issuer can use to retrieve the JSON Web Key Set used to verify a JWT."""

    OPEN_ID_DISCOVERY = "OPEN_ID_DISCOVERY"

    __str__ = str.__str__


JwksRetrievalOptionOrStr: TypeAlias = Annotated[JwksRetrievalOption | str, open_enum_validator(JwksRetrievalOption)]
