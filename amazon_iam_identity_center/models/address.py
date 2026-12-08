from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Address(SdkBaseModel):
    street_address: Optional[str] = Field(default=UNSET, alias="StreetAddress")
    """The street of the address."""

    locality: Optional[str] = Field(default=UNSET, alias="Locality")
    """A string of the address locality."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The region of the address."""

    postal_code: Optional[str] = Field(default=UNSET, alias="PostalCode")
    """The postal code of the address."""

    country: Optional[str] = Field(default=UNSET, alias="Country")
    """The country of the address."""

    formatted: Optional[str] = Field(default=UNSET, alias="Formatted")
    """A string containing a formatted version of the address for display."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """A string representing the type of address. For example, "Home."
    """

    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """A Boolean value representing whether this is the primary address for the associated resource."""


class AddressDict(TypedDict):
    street_address: NotRequired[str]
    locality: NotRequired[str]
    region: NotRequired[str]
    postal_code: NotRequired[str]
    country: NotRequired[str]
    formatted: NotRequired[str]
    type_: NotRequired[str]
    primary: NotRequired[bool]
