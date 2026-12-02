# gui.impl.gen.view_models.views.lobby.page.header.user_info_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.page.header.user_info_model
- **Objects:** 67
- **Updated:** 2026-12-02 11:08:59

## Objects

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/page/header/user_info_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IntEnum", 
    "SteamEmailStatusEnum", 
    "UserInfoModel", 
    "ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.IntEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.IntEnum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.SteamEmailStatusEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.SteamEmailStatusEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.SteamEmailStatusEnum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "getAnonymized", 
    "getBadgeID", 
    "getClanAbbrev", 
    "getEmail", 
    "getHasSteamAccount", 
    "getIsInClan", 
    "getRoleInClan", 
    "getSteamEmailStatus", 
    "getSuffixBadgeID", 
    "getTeamKiller", 
    "getUserName", 
    "setAnonymized", 
    "setBadgeID", 
    "setClanAbbrev", 
    "setEmail", 
    "setHasSteamAccount", 
    "setIsInClan", 
    "setRoleInClan", 
    "setSteamEmailStatus", 
    "setSuffixBadgeID", 
    "setTeamKiller", 
    "setUserName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getAnonymized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getBadgeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Clans and Team Play, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getEmail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getHasSteamAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getIsInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Clans and Team Play, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getRoleInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Clans and Team Play, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getSteamEmailStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getSuffixBadgeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getTeamKiller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setAnonymized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setBadgeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Clans and Team Play, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setEmail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setHasSteamAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setIsInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Clans and Team Play, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setRoleInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Clans and Team Play, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setSteamEmailStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setSuffixBadgeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setTeamKiller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

## Relationships

- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getEmail (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setSteamEmailStatus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setBadgeID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getAnonymized (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setEmail (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getSteamEmailStatus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getIsInClan (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getTeamKiller (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getBadgeID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setClanAbbrev (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setTeamKiller (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setSuffixBadgeID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getClanAbbrev (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setHasSteamAccount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setAnonymized (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setRoleInClan (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.setIsInClan (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getRoleInClan (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getHasSteamAccount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.UserInfoModel.getSuffixBadgeID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.IntEnum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.IntEnum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.SteamEmailStatusEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.SteamEmailStatusEnum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.SteamEmailStatusEnum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.page.header.user_info_model.ViewModel.commit (Runtime class dictionary)