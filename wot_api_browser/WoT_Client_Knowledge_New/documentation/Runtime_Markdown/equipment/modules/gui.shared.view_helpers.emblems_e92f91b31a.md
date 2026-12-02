# gui.shared.view_helpers.emblems

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.view_helpers.emblems
- **Objects:** 59
- **Updated:** 2026-12-02 11:17:36

## Objects

### gui.shared.view_helpers.emblems

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/view_helpers/emblems.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ClanEmblemsHelper", 
    "EmblemSize", 
    "ILobbyContext", 
    "ImageHelper", 
    "IntEnum", 
    "absolute_import", 
    "clan_settings", 
    "dependency", 
    "getClanEmblemURL", 
    "partial", 
    "readLocalImage"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.emblems.ClanEmblemsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ClanEmblemsHelper__default", 
    "_ClanEmblemsHelper__makeRequest", 
    "getDefaultClanEmblem", 
    "onClanEmblem128x128Received", 
    "onClanEmblem16x16Received", 
    "onClanEmblem256x256Received", 
    "onClanEmblem32x32Received", 
    "onClanEmblem64x64Received", 
    "requestClanEmblem128x128", 
    "requestClanEmblem16x16", 
    "requestClanEmblem256x256", 
    "requestClanEmblem32x32", 
    "requestClanEmblem64x64"
  ], 
  "bases": [
    "gui.shared.image_helper.ImageHelper"
  ]
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.emblems.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, size, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.getDefaultClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem128x128Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem16x16Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem256x256Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem32x32Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem64x64Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem128x128

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem256x256

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem32x32

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem64x64

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.emblems.EmblemSize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "SIZE_128", 
    "SIZE_16", 
    "SIZE_256", 
    "SIZE_32", 
    "SIZE_64", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.emblems.EmblemSize._member_type_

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
  "owner_class": "gui.shared.view_helpers.emblems.EmblemSize"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Clans and Team Play, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Resources and Configuration

### gui.shared.view_helpers.emblems.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Events and Handlers, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Resources and Configuration

### gui.shared.view_helpers.emblems.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Localization and Text

### gui.shared.view_helpers.emblems.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.ImageHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getMemoryTexturePath", 
    "removeTextureFromMemory", 
    "requestImageByUrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.emblems.ImageHelper.getMemoryTexturePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ImageHelper"
}

**Additional Topics:** User Interface, File System and Packages, Localization and Text, Graphics and Rendering

### gui.shared.view_helpers.emblems.ImageHelper.removeTextureFromMemory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (textureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ImageHelper"
}

**Additional Topics:** User Interface, Localization and Text, Graphics and Rendering

### gui.shared.view_helpers.emblems.ImageHelper.requestImageByUrl

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.emblems.ImageHelper"
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.emblems.IntEnum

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

**Additional Topics:** User Interface

### gui.shared.view_helpers.emblems.IntEnum._member_type_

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
  "owner_class": "gui.shared.view_helpers.emblems.IntEnum"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.view_helpers.emblems.getClanEmblemURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanDbID, size)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.emblems.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.emblems.readLocalImage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.view_helpers.emblems - **IMPORTS** -> gui.clans.settings (Runtime module namespace reference)
- gui.shared.view_helpers.emblems.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.emblems.EmblemSize - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.shared.view_helpers.emblems.EmblemSize - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.EmblemSize._member_type_ (Runtime class dictionary)
- gui.shared.view_helpers.emblems - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.view_helpers.emblems.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.shared.view_helpers.emblems.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.view_helpers.emblems.IntEnum - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.IntEnum._member_type_ (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **INHERITS** -> gui.shared.image_helper.ImageHelper (Runtime class __bases__)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem128x128 (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem256x256 (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper.getDefaultClanEmblem (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem64x64Received (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem256x256Received (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem128x128Received (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem16x16Received (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem16x16 (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem32x32Received (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem32x32 (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem64x64 (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.view_helpers.emblems.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.update (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.view_helpers.emblems.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.view_helpers.emblems.ILobbyContext - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ImageHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.emblems.ImageHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ImageHelper.getMemoryTexturePath (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ImageHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ImageHelper.requestImageByUrl (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ImageHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.emblems.ImageHelper.removeTextureFromMemory (Runtime class dictionary)