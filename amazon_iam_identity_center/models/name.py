from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Name(SdkBaseModel):
    formatted: Optional[str] = Field(default=UNSET, alias="Formatted")
    """A string containing a formatted version of the name for display."""

    family_name: Optional[str] = Field(default=UNSET, alias="FamilyName")
    """The family name of the user."""

    given_name: Optional[str] = Field(default=UNSET, alias="GivenName")
    """The given name of the user."""

    middle_name: Optional[str] = Field(default=UNSET, alias="MiddleName")
    """The middle name of the user."""

    honorific_prefix: Optional[str] = Field(default=UNSET, alias="HonorificPrefix")
    """The honorific prefix of the user. For example, "Dr."
    """

    honorific_suffix: Optional[str] = Field(default=UNSET, alias="HonorificSuffix")
    """The honorific suffix of the user. For example, "M.D."
    """


class NameDict(TypedDict):
    formatted: NotRequired[str]
    family_name: NotRequired[str]
    given_name: NotRequired[str]
    middle_name: NotRequired[str]
    honorific_prefix: NotRequired[str]
    honorific_suffix: NotRequired[str]
