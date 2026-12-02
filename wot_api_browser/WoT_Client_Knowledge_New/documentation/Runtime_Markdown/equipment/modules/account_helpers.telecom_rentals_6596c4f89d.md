# account_helpers.telecom_rentals

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.telecom_rentals
- **Objects:** 107
- **Updated:** 2026-12-02 10:57:17

## Objects

### account_helpers.telecom_rentals

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/telecom_rentals.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AccountCommands", 
    "AccountSyncData", 
    "Event", 
    "IItemsCache", 
    "ILobbyContext", 
    "PARTNERSHIP_BLOCKED_TOKEN_NAME", 
    "PARTNERSHIP_TOKEN_NAME", 
    "PartnershipState", 
    "REQ_CRITERIA", 
    "ROSTER_EXPIRATION_TOKEN_NAME", 
    "TelecomRentals", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "settings", 
    "typing"
  ]
}

### account_helpers.telecom_rentals.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers

### account_helpers.telecom_rentals.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.Event"
}

**Additional Topics:** Events and Handlers

### account_helpers.telecom_rentals.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### account_helpers.telecom_rentals.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

**Additional Topics:** Vehicles

### account_helpers.telecom_rentals.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

### account_helpers.telecom_rentals.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

### account_helpers.telecom_rentals.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

### account_helpers.telecom_rentals.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

### account_helpers.telecom_rentals.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

### account_helpers.telecom_rentals.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.telecom_rentals.IItemsCache"
}

**Additional Topics:** Client-Server Communication

### account_helpers.telecom_rentals.ILobbyContext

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

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.telecom_rentals.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.telecom_rentals.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text

### account_helpers.telecom_rentals.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.ILobbyContext"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.PARTNERSHIP_BLOCKED_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom_partnership_blocked_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### account_helpers.telecom_rentals.PARTNERSHIP_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom_partnership_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### account_helpers.telecom_rentals.PartnershipState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE_PARTNERSHIP", 
    "BLOCKED_PARTNERSHIP", 
    "NO_PARTNERSHIP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### account_helpers.telecom_rentals.PartnershipState._member_type_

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
  "owner_class": "account_helpers.telecom_rentals.PartnershipState"
}

**Additional Topics:** Localization and Text

### account_helpers.telecom_rentals.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.telecom_rentals.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic

### account_helpers.telecom_rentals.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills

### account_helpers.telecom_rentals.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills

### account_helpers.telecom_rentals.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### account_helpers.telecom_rentals.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells

### account_helpers.telecom_rentals.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

**Additional Topics:** Vehicles

### account_helpers.telecom_rentals.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

### account_helpers.telecom_rentals.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.REQ_CRITERIA"
}

**Additional Topics:** Vehicles

### account_helpers.telecom_rentals.ROSTER_EXPIRATION_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom_roster_expiration_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Matchmaker and Matchmaking

### account_helpers.telecom_rentals.TelecomRentals

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_lobbyContext", 
    "_onCmdResponseReceived", 
    "getAvailableRentCount", 
    "getRentsPending", 
    "getRosterExpirationTime", 
    "getTotalRentCount", 
    "hasPartnership", 
    "isActive", 
    "isBlocked", 
    "itemsCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetRentsPending", 
    "setAccount", 
    "setRentPending", 
    "setRentalTokensDev", 
    "simulateRentTank", 
    "synchronize", 
    "togglePartnership"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.telecom_rentals.TelecomRentals._onCmdResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

**Additional Topics:** Client-Server Communication

### account_helpers.telecom_rentals.TelecomRentals.getAvailableRentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.getRentsPending

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.getRosterExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

**Additional Topics:** Matchmaker and Matchmaking

### account_helpers.telecom_rentals.TelecomRentals.getTotalRentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.hasPartnership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.isBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.resetRentsPending

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.setRentPending

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.setRentalTokensDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals.TelecomRentals.simulateRentTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

**Additional Topics:** Vehicles

### account_helpers.telecom_rentals.TelecomRentals.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

**Additional Topics:** Client-Server Communication

### account_helpers.telecom_rentals.TelecomRentals.togglePartnership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partnershipState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.telecom_rentals.TelecomRentals"
}

### account_helpers.telecom_rentals._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- account_helpers.telecom_rentals - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.telecom_rentals - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.telecom_rentals - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)
- account_helpers.telecom_rentals.PartnershipState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- account_helpers.telecom_rentals.PartnershipState - **DECLARES_METHOD** -> account_helpers.telecom_rentals.PartnershipState._member_type_ (Runtime class dictionary)
- account_helpers.telecom_rentals - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.telecom_rentals - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.telecom_rentals.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- account_helpers.telecom_rentals.IItemsCache - **DECLARES_PROPERTY** -> account_helpers.telecom_rentals.IItemsCache.waitForSync (Runtime property descriptor)
- account_helpers.telecom_rentals.IItemsCache - **DECLARES_PROPERTY** -> account_helpers.telecom_rentals.IItemsCache.items (Runtime property descriptor)
- account_helpers.telecom_rentals.IItemsCache - **DECLARES_PROPERTY** -> account_helpers.telecom_rentals.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- account_helpers.telecom_rentals.IItemsCache - **DECLARES_METHOD** -> account_helpers.telecom_rentals.IItemsCache.update (Runtime class dictionary)
- account_helpers.telecom_rentals.IItemsCache - **DECLARES_METHOD** -> account_helpers.telecom_rentals.IItemsCache.fini (Runtime class dictionary)
- account_helpers.telecom_rentals.IItemsCache - **DECLARES_METHOD** -> account_helpers.telecom_rentals.IItemsCache.init (Runtime class dictionary)
- account_helpers.telecom_rentals.IItemsCache - **DECLARES_METHOD** -> account_helpers.telecom_rentals.IItemsCache.onDisconnected (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.getCredentials (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.getRegionCode (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.getServerSettings (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_PROPERTY** -> account_helpers.telecom_rentals.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.isAccountComplete (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.getPeripheryName (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.setCredentials (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.update (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.setServerSettings (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.setAccountComplete (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.getBattlesCount (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.clear (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.getGuiCtx (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_PROPERTY** -> account_helpers.telecom_rentals.ILobbyContext.collectUiStats (Runtime property descriptor)
- account_helpers.telecom_rentals.ILobbyContext - **DECLARES_METHOD** -> account_helpers.telecom_rentals.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.telecom_rentals - **IMPORTS** -> typing (Runtime module namespace reference)
- account_helpers.telecom_rentals.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.NONE (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.SHELL (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.SECRET (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.BADGE (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.ALL (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- account_helpers.telecom_rentals.REQ_CRITERIA - **DECLARES_METHOD** -> account_helpers.telecom_rentals.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- account_helpers.telecom_rentals.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- account_helpers.telecom_rentals.Event - **DECLARES_METHOD** -> account_helpers.telecom_rentals.Event.clear (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.resetRentsPending (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals._onCmdResponseReceived (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.getRentsPending (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.setAccount (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.hasPartnership (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.simulateRentTank (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.getTotalRentCount (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.togglePartnership (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.setRentalTokensDev (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.isBlocked (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.getRosterExpirationTime (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.synchronize (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.isActive (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.setRentPending (Runtime class dictionary)
- account_helpers.telecom_rentals.TelecomRentals - **DECLARES_METHOD** -> account_helpers.telecom_rentals.TelecomRentals.getAvailableRentCount (Runtime class dictionary)
- account_helpers.telecom_rentals - **IMPORTS** -> account_helpers.AccountSyncData (Runtime module namespace reference)