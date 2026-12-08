from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address import Address, AddressDict
from .email import Email, EmailDict
from .name import Name, NameDict
from .phone_number import PhoneNumber, PhoneNumberDict
from .photo import Photo, PhotoDict
from .role import Role, RoleDict


class CreateUserRequest(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store. You can specify the identity store by ID or by Amazon
    Resource Name (ARN). For example, identity store ID d-1234567890 or identity store ARN
    arn:aws:identitystore::111122223333:identitystore/d-1234567890."""

    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """A unique string used to identify the user. The length limit is 128 characters. This value can consist of letters,
    accented characters, symbols, numbers, and punctuation. This value is specified at the time the user is created and
    stored as an attribute of the user object in the identity store. Administrator and AWSAdministrators are reserved
    names and can't be used for users or groups."""

    name: Optional[Name] = Field(default=UNSET, alias="Name")
    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """A string containing the name of the user. This value is typically formatted for display when the user is
    referenced. For example, "John Doe." When used in IAM Identity Center, this parameter is required."""

    nick_name: Optional[str] = Field(default=UNSET, alias="NickName")
    """A string containing an alternate name for the user."""

    profile_url: Optional[str] = Field(default=UNSET, alias="ProfileUrl")
    """A string containing a URL that might be associated with the user."""

    emails: Optional[list[Email]] = Field(default=UNSET, alias="Emails")
    """A list of Email objects containing email addresses associated with the user."""

    addresses: Optional[list[Address]] = Field(default=UNSET, alias="Addresses")
    """A list of Address objects containing addresses associated with the user."""

    phone_numbers: Optional[list[PhoneNumber]] = Field(default=UNSET, alias="PhoneNumbers")
    """A list of PhoneNumber objects containing phone numbers associated with the user."""

    user_type: Optional[str] = Field(default=UNSET, alias="UserType")
    """A string indicating the type of user. Possible values are left unspecified. The value can vary based on your
    specific use case."""

    title: Optional[str] = Field(default=UNSET, alias="Title")
    """A string containing the title of the user. Possible values are left unspecified. The value can vary based on your
    specific use case."""

    preferred_language: Optional[str] = Field(default=UNSET, alias="PreferredLanguage")
    """A string containing the preferred language of the user. For example, "American English" or "en-us."
    """

    locale: Optional[str] = Field(default=UNSET, alias="Locale")
    """A string containing the geographical region or location of the user."""

    timezone: Optional[str] = Field(default=UNSET, alias="Timezone")
    """A string containing the time zone of the user."""

    photos: Optional[list[Photo]] = Field(default=UNSET, alias="Photos")
    """A list of photos associated with the user. You can add up to 3 photos per user. Each photo can include a value,
    type, display name, and primary designation."""

    website: Optional[str] = Field(default=UNSET, alias="Website")
    """The user's personal website or blog URL. This field allows users to provide a link to their personal or
    professional website."""

    birthdate: Optional[str] = Field(default=UNSET, alias="Birthdate")
    """The user's birthdate in YYYY-MM-DD format. This field supports standard date format for storing personal
    information."""

    roles: Optional[list[Role]] = Field(default=UNSET, alias="Roles")
    """A list of Role objects containing roles associated with the user."""

    extensions: Optional[dict[str, dict[str, Any]]] = Field(default=UNSET, alias="Extensions")
    """A map with additional attribute extensions for the user. Each map key corresponds to an extension name, while map
    values represent extension data in Document type (not supported by Java V1, Go V1 and older versions of the CLI).
    aws:identitystore:enterprise is the only supported extension name."""


class CreateUserRequestDict(TypedDict):
    identity_store_id: str
    user_name: NotRequired[str]
    name: NotRequired[NameDict]
    display_name: NotRequired[str]
    nick_name: NotRequired[str]
    profile_url: NotRequired[str]
    emails: NotRequired[list[EmailDict]]
    addresses: NotRequired[list[AddressDict]]
    phone_numbers: NotRequired[list[PhoneNumberDict]]
    user_type: NotRequired[str]
    title: NotRequired[str]
    preferred_language: NotRequired[str]
    locale: NotRequired[str]
    timezone: NotRequired[str]
    photos: NotRequired[list[PhotoDict]]
    website: NotRequired[str]
    birthdate: NotRequired[str]
    roles: NotRequired[list[RoleDict]]
    extensions: NotRequired[dict[str, dict[str, Any]]]
