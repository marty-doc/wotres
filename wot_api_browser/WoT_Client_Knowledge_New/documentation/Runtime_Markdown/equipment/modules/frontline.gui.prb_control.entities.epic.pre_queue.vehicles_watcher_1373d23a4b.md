# frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher
- **Objects:** 350
- **Updated:** 2026-12-02 10:59:17

## Objects

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/prb_control/entities/epic/pre_queue/vehicles_watcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_MODE_VEH_TAGS_EXCEPT_EPIC", 
    "BaseVehiclesWatcher", 
    "EpicVehiclesWatcher", 
    "IItemsCache", 
    "ILobbyContext", 
    "REQ_CRITERIA", 
    "Vehicle", 
    "absolute_import", 
    "chain", 
    "dependency", 
    "isVehLevelUnlockableInBattle", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Python API and Object Model, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles, Vehicle Physics and Movement

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Progression and Economy, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Turrets and Guns, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Turrets and Guns

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Turrets and Guns, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Progression and Economy, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Progression and Economy, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Progression and Economy, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Progression and Economy, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Matchmaker and Matchmaking, Progression and Economy

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Animation, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles, Vehicle Physics and Movement

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Progression and Economy, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Progression and Economy, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Turrets and Guns, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.chain"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.chain"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.isVehLevelUnlockableInBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Vehicles

### frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

## Relationships

- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.chain - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.chain.from_iterable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.chain - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.chain.next (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._update (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher.start (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher.stop (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getCredentials (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.setCredentials (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.update (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.clear (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.typeDescr (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoReturn (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasTurrets (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._calcSellPrice (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.roleLabel (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.radio (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRentPromotion (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.lastCrew (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._getShortInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isGroupReady (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isLocked (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getExtraIconInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.roleActions (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.consumables (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentalIsActive (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.searchableShortUserName (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.settings (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.gun (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.initCrew (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRestoreAvailable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getAnchors (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__createModules (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.clanLock (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.optDevices (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.postProgression (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.installPostProgressionItem (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isPostProgressionExists (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isWheeledTech (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.tags (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._buildCrew (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.searchableUserName (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isSelected (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isPostProgressionActive (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.mayRent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getNewC11nItems (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasNationGroup (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.miscAttrs (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.setOutfits (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isEvent (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getOutfitComponent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isPurchased (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoRepair (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.chassis (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoLoadFull (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.typeBigIconResource (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.bonuses (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._compare (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isTelecomRent (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.buyPrices (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isStorageHidden (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.canSell (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.tradeOffPrice (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isWotPlus (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.checkUndamagedState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.turret (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isInBattle (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getGUIEmblemID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.lock (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCollectible (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.type (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.engine (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rotationGroupIdx (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isInUnit (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.iconContour (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getPerfectCrew (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.battleBoosters (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.repairCost (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.canNotBeSold (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.setupLayouts (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getMechanics (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isSeasonRent (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.discountPercentage (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isEarnCrystals (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasConsumables (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAwaitingBattle (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._parserOptDevs (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.roleActionsLabels (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isReadyToFight (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isScout (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRoleSlotExists (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.restorePrice (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getSimilarCrew (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isFreeXpReserve (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasBonusCamo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.typeOfLockingArena (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rotationGroupNum (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCrewLocked (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.longUserName (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isXPToTman (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.setCustomState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoEquipFull (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAmmoEmpty (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasStyle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.typeUserName (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasBattleTurrets (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.currentSeasonRent (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.clearCustomState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentLeftTime (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.mayPurchase (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasOutfit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isFavorite (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.iconSmall (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasLockMode (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isObserver (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRecentlyRestored (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasRentPackages (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.unlockedBy (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.canTradeIn (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isExternalRent (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isBroken (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.maxRentDuration (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.crew (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRented (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoEquip (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isSecret (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.ammoMinSize (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCrewHidden (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRestorePossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.iconUniqueLight (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.postProgressionAvailability (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.dailyXPFactor (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentCompensation (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getUnlocksDescr (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isPremiumIGR (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.name (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isTelecomDealOver (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.level (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.canTradeOff (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasOptionalDevices (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getRentPackage (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isPreviewAllowed (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoRentStyle (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isPremium (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasLimitedRestore (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isFreeExchange (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.groupIDs (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isTelecom (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentExpiryTime (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentLeftBattles (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isUnique (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isTradeInAvailable (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasModulesToSelect (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.health (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.setCustomOutfit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.invID (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentalIsOver (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.ammoMaxSize (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentLeftWins (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRentable (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasShells (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._getDescriptor (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.createAppliedOutfits (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isFullyElite (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.modules (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.outfits (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getCrewWithSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isDisabledForBuy (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.iconUnique (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.minRentDuration (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAmmoFull (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getShopIcon (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoLoad (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.xp (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasDisclaimer (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isInPrebattle (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCustomStateSet (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.clearPostProgression (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.shells (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isDisabled (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.mayRestore (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRentAvailable (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isCrewFull (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._mayPurchase (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAlive (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._parseCompDescr (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.compactDescr (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.battleAbilities (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isElite (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isSpecial (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isUnrecoverable (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOutfitLocked (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.fuelTank (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.fullDescription (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentPackages (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.copyCrew (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getDisclaimerTag (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.crewIndices (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._sortByType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.hasCrew (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isEquipmentLocked (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getCustomState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.calcCrewBonuses (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.activeInNationGroup (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.modelState (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.role (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isModeHidden (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.minRentPrice (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRoleSlotActive (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.icon (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.userName (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getOutfit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.installPostProgression (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.shortUserName (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.rentExpiryState (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.getBonusCamo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.Vehicle.isRotationApplied (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.NONE (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.SHELL (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.SECRET (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.BADGE (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.ALL (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.EpicVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.EpicVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.EpicVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.EpicVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.EpicVehiclesWatcher._EpicVehiclesWatcher__getWillBeUnlockedVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.EpicVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.vehicles_watcher.EpicVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)