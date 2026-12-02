# grinch.gui.prb_control.entities.squad.vehicles_watcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.gui.prb_control.entities.squad.vehicles_watcher
- **Objects:** 93
- **Updated:** 2026-12-02 11:00:31

## Objects

### grinch.gui.prb_control.entities.squad.vehicles_watcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/prb_control/entities/squad/vehicles_watcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseVehiclesWatcher", 
    "GrinchVehiclesWatcher", 
    "IItemsCache", 
    "ILobbyContext", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_BaseVehiclesWatcher__compareVehStateByPriority", 
    "_BaseVehiclesWatcher__itemsCache", 
    "_BaseVehiclesWatcher__setCustomStates", 
    "_VEH_STATE_PRIORITIES", 
    "_clearCustomsStates", 
    "_getUnsuitableVehicles", 
    "_getUnsuitableVehiclesBase", 
    "_getVehiclesCustomStates", 
    "_update", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.GrinchVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.GrinchVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.GrinchVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache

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

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA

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

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, User Interface

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._update (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher.start (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher.stop (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.GrinchVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.GrinchVehiclesWatcher - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.GrinchVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getCredentials (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.setCredentials (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.update (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.clear (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.NONE (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.SHELL (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.SECRET (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.BADGE (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.ALL (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.vehicles_watcher.REQ_CRITERIA.BOOSTER (Runtime class dictionary)