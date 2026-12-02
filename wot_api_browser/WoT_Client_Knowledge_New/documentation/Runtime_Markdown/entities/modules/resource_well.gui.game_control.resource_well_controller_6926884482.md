# resource_well.gui.game_control.resource_well_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/resource_well.gui.game_control.resource_well_controller
- **Objects:** 190
- **Updated:** 2026-12-02 11:22:36

## Objects

### resource_well.gui.game_control.resource_well_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AsyncSemaphore", 
    "DEFAULT_SEASON_NUMBER", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "IItemsCache", 
    "ILobbyContext", 
    "IResourceWellController", 
    "PurchaseMode", 
    "RESOURCE_WELL_GAME_PARAMS_KEY", 
    "RESOURCE_WELL_PDATA_KEY", 
    "ResourceWellConfig", 
    "ResourceWellController", 
    "ResourceWellNumberRequester", 
    "ResourceWellSyncData", 
    "SimpleNotifier", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_playerEvents", 
    "getForbiddenAccountToken", 
    "iteritems", 
    "itervalues", 
    "logging", 
    "makeTupleByDict", 
    "serverSettingsChangeListener", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.AsyncSemaphore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_cancel", 
    "acquire", 
    "destroy", 
    "release"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.AsyncSemaphore._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.AsyncSemaphore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.AsyncSemaphore.acquire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.AsyncSemaphore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.AsyncSemaphore.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.AsyncSemaphore"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, User Interface

### resource_well.gui.game_control.resource_well_controller.AsyncSemaphore.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.AsyncSemaphore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.DEFAULT_SEASON_NUMBER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### resource_well.gui.game_control.resource_well_controller.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### resource_well.gui.game_control.resource_well_controller.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### resource_well.gui.game_control.resource_well_controller.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### resource_well.gui.game_control.resource_well_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### resource_well.gui.game_control.resource_well_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.PurchaseMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.PurchaseMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.PurchaseMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.RESOURCE_WELL_GAME_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

resource_well_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.RESOURCE_WELL_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

resourceWell

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ResourceWellConfig__packRewardsConfigs", 
    "defaults", 
    "getParentRewardID", 
    "getRewardConfig", 
    "getSortedRewardsByOrder", 
    "replace"
  ], 
  "bases": [
    "resource_well.helpers.server_settings._ResourceWellConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig._ResourceWellConfig__packRewardsConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Progression and Economy

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.getParentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Progression and Economy

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.getRewardConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Progression and Economy

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.getSortedRewardsByOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Progression and Economy

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### resource_well.gui.game_control.resource_well_controller.ResourceWellController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "_ResourceWellController__clear", 
    "_ResourceWellController__clearNumberRequesters", 
    "_ResourceWellController__createConfig", 
    "_ResourceWellController__getInitialRemainingValues", 
    "_ResourceWellController__getRegularRewardLeftCount", 
    "_ResourceWellController__getSerialRewardLeftCount", 
    "_ResourceWellController__getTimeLeft", 
    "_ResourceWellController__initNumberRequesters", 
    "_ResourceWellController__itemsCache", 
    "_ResourceWellController__lobbyContext", 
    "_ResourceWellController__onClientUpdated", 
    "_ResourceWellController__onEventStateChange", 
    "_ResourceWellController__onEventUpdated", 
    "_ResourceWellController__onInventoryUpdated", 
    "_ResourceWellController__onRequesterUpdated", 
    "_ResourceWellController__onServerSettingsChanged", 
    "_ResourceWellController__onTokensUpdated", 
    "_ResourceWellController__setNumberInitialValues", 
    "_ResourceWellController__stop", 
    "_ResourceWellController__validateNumberRequesters", 
    "_getCallbacks", 
    "_getEvents", 
    "config", 
    "fini", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "init", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.resource_well.IResourceWellController", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__clearNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__createConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getInitialRemainingValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getRegularRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getSerialRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__initNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onEventStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onEventUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onInventoryUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onRequesterUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__setNumberInitialValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__validateNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_ResourceWellNumberRequester__getChannelName", 
    "_ResourceWellNumberRequester__onClosed", 
    "_ResourceWellNumberRequester__onMessage", 
    "_ResourceWellNumberRequester__reactiveCommunication", 
    "_ResourceWellNumberRequester__subscribe", 
    "_ResourceWellNumberRequester__unsubscribe", 
    "clear", 
    "getGivenValues", 
    "getRemainingValues", 
    "getValuesLeft", 
    "isActive", 
    "isDataAvailable", 
    "setInitialValues", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__getChannelName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__onClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__onMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.getGivenValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.getRemainingValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.getValuesLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.isDataAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.setInitialValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialValues)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getInitialNumberAmounts", 
    "getReward", 
    "getSeason", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getInitialNumberAmounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### resource_well.gui.game_control.resource_well_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.getForbiddenAccountToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.game_control.resource_well_controller.serverSettingsChangeListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*configKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, Events and Handlers

## Relationships

- resource_well.gui.game_control.resource_well_controller.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.EventsHandler - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventsHandler - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.EventsHandler._getListeners (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventsHandler - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventsHandler - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventsHandler - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.EventsHandler._subscribe (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventsHandler - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.EventsHandler._getEvents (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.PurchaseMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.PurchaseMode - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.PurchaseMode._member_type_ (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.AsyncSemaphore - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.AsyncSemaphore - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.AsyncSemaphore._cancel (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.AsyncSemaphore - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.AsyncSemaphore.release (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.AsyncSemaphore - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.AsyncSemaphore.destroy (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.AsyncSemaphore - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.AsyncSemaphore.acquire (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.SimpleNotifier - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig - **INHERITS** -> resource_well.helpers.server_settings._ResourceWellConfig (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.getSortedRewardsByOrder (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.getRewardConfig (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellConfig._ResourceWellConfig__packRewardsConfigs (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.replace (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.defaults (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.getParentRewardID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- resource_well.gui.game_control.resource_well_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__onMessage (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.isDataAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.getRemainingValues (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.stop (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__onClosed (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__getChannelName (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_PROPERTY** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.isActive (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__unsubscribe (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__subscribe (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.getValuesLeft (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.clear (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.getGivenValues (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.setInitialValues (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.start (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_PROPERTY** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.update (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.clear (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_PROPERTY** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_PROPERTY** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **INHERITS** -> skeletons.gui.resource_well.IResourceWellController (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getInitialRemainingValues (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._getCallbacks (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.fini (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onRequesterUpdated (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getTimeLeft (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onClientUpdated (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onTokensUpdated (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.onLobbyInited (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onInventoryUpdated (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.init (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getSerialRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__clearNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getRegularRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__stop (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onEventUpdated (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__clear (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_PROPERTY** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.config (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onServerSettingsChanged (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__validateNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.onDisconnected (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__createConfig (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__setNumberInitialValues (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__initNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onEventStateChange (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.onAvatarBecomePlayer (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController._getEvents (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- resource_well.gui.game_control.resource_well_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.EventManager - **DECLARES_PROPERTY** -> resource_well.gui.game_control.resource_well_controller.EventManager.hasAnyListener (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.EventManager - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.EventManager.clear (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventManager - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.EventManager.register (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getReward (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getSeason (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getInitialNumberAmounts (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.clear (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.update (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getBalance (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- resource_well.gui.game_control.resource_well_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- resource_well.gui.game_control.resource_well_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- resource_well.gui.game_control.resource_well_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.IItemsCache - **DECLARES_PROPERTY** -> resource_well.gui.game_control.resource_well_controller.IItemsCache.waitForSync (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.IItemsCache - **DECLARES_PROPERTY** -> resource_well.gui.game_control.resource_well_controller.IItemsCache.items (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.IItemsCache - **DECLARES_PROPERTY** -> resource_well.gui.game_control.resource_well_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.IItemsCache - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IItemsCache.update (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IItemsCache - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IItemsCache.fini (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IItemsCache - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IItemsCache.init (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IItemsCache - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.Event - **DECLARES_METHOD** -> resource_well.gui.game_control.resource_well_controller.Event.clear (Runtime class dictionary)