# gui.platform.base.statuses.controller_mixin

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.platform.base.statuses.controller_mixin
- **Objects:** 74
- **Updated:** 2026-12-02 11:14:53

## Objects

### gui.platform.base.statuses.controller_mixin

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/base/statuses/controller_mixin.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT_CONTEXT", 
    "IItemsCache", 
    "ILobbyContext", 
    "Status", 
    "StatusEventsManager", 
    "StatusTypes", 
    "StatusesMixin", 
    "dependency", 
    "g_playerEvents", 
    "operator", 
    "partial", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.DEFAULT_CONTEXT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<default_ctx>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### gui.platform.base.statuses.controller_mixin.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.base.statuses.controller_mixin.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.platform.base.statuses.controller_mixin.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.base.statuses.controller_mixin.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.base.statuses.controller_mixin.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.Status

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_data", 
    "_type", 
    "data", 
    "isUndefined", 
    "type", 
    "typeIs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.Status.data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.Status"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.Status.isUndefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.Status"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.Status.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.Status"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.Status.typeIs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.Status"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusEventsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_get", 
    "clear", 
    "send", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusEventsManager._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context, statusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusEventsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusEventsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusEventsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusEventsManager.send

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusEventsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusEventsManager.subscribe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusEventsManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusEventsManager.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusEventsManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusTypes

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusTypes._member_type_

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
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DEFAULT_STATUS", 
    "_checkIsEnabled", 
    "_checkStatusTokens", 
    "_getStatus", 
    "_getStatusTokensSettings", 
    "_onClientUpdated", 
    "_onServerSettingsChanged", 
    "_processStatusTokens", 
    "_serverSettings", 
    "_start", 
    "_stop", 
    "_updateStatus", 
    "fini", 
    "getCurrentStatus", 
    "itemsCache", 
    "lobbyContext", 
    "statusEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin._checkIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin._checkStatusTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin._getStatusTokensSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.platform.base.statuses.controller_mixin.StatusesMixin._onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin._processStatusTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface

### gui.platform.base.statuses.controller_mixin.StatusesMixin._serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin._updateStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin.getCurrentStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.StatusesMixin.statusEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.controller_mixin.partial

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.platform.base.statuses.controller_mixin.Status - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin.Status - **DECLARES_PROPERTY** -> gui.platform.base.statuses.controller_mixin.Status.data (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.Status - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.Status.typeIs (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.Status - **DECLARES_PROPERTY** -> gui.platform.base.statuses.controller_mixin.Status.type (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.Status - **DECLARES_PROPERTY** -> gui.platform.base.statuses.controller_mixin.Status.isUndefined (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.platform.base.statuses.controller_mixin.StatusEventsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin.StatusEventsManager - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusEventsManager.subscribe (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusEventsManager - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusEventsManager.unsubscribe (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusEventsManager - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusEventsManager.send (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusEventsManager - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusEventsManager._get (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusEventsManager - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusEventsManager.clear (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.platform.base.statuses.controller_mixin.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin.IItemsCache - **DECLARES_PROPERTY** -> gui.platform.base.statuses.controller_mixin.IItemsCache.waitForSync (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.IItemsCache - **DECLARES_PROPERTY** -> gui.platform.base.statuses.controller_mixin.IItemsCache.items (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.IItemsCache - **DECLARES_PROPERTY** -> gui.platform.base.statuses.controller_mixin.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.IItemsCache - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.IItemsCache.update (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.IItemsCache - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.IItemsCache.fini (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.IItemsCache - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.IItemsCache.init (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.IItemsCache - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_PROPERTY** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.update (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.clear (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_PROPERTY** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.ILobbyContext - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.base.statuses.controller_mixin - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.platform.base.statuses.controller_mixin.StatusTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin.StatusTypes - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusTypes._member_type_ (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusesMixin._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusesMixin._stop (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusesMixin.fini (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_PROPERTY** -> gui.platform.base.statuses.controller_mixin.StatusesMixin.statusEvents (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusesMixin._onClientUpdated (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusesMixin._checkIsEnabled (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusesMixin.getCurrentStatus (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_PROPERTY** -> gui.platform.base.statuses.controller_mixin.StatusesMixin._serverSettings (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusesMixin._start (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusesMixin._processStatusTokens (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusesMixin._updateStatus (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusesMixin._onServerSettingsChanged (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusesMixin._getStatus (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin - **DECLARES_METHOD** -> gui.platform.base.statuses.controller_mixin.StatusesMixin._checkStatusTokens (Runtime class dictionary)