# last_stand.gui.prb_control.entities.vehicles_watcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.prb_control.entities.vehicles_watcher
- **Objects:** 82
- **Updated:** 2026-12-02 11:21:15

## Objects

### last_stand.gui.prb_control.entities.vehicles_watcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/prb_control/entities/vehicles_watcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseVehiclesWatcher", 
    "FORBIDDEN_VEHICLE_TAGS", 
    "IItemsCache", 
    "ILSController", 
    "REQ_CRITERIA", 
    "VehiclesWatcher", 
    "absolute_import", 
    "dependency", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher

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

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache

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

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA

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

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.VehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.VehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.VehiclesWatcher"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicles_watcher.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._update (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher.start (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher.stop (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.NONE (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.SHELL (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.SECRET (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.BADGE (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.ALL (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.VehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- last_stand.gui.prb_control.entities.vehicles_watcher.VehiclesWatcher - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.vehicles_watcher.VehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)