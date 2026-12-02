# last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component
- **Objects:** 84
- **Updated:** 2026-12-02 11:21:07

## Objects

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicles_filter_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ALL_MODE_VEHICLE_CRITERIA", 
    "CACHE_SYNC_REASON", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILSController", 
    "IVehicleFilter", 
    "LSVehiclesFilterComponent", 
    "REQ_CRITERIA", 
    "_VEHICLE_UPDATES", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ALL_MODE_VEHICLE_CRITERIA

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache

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

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController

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

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "criteria", 
    "destroy", 
    "initialize", 
    "onDiff", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LSVehiclesFilterComponent__createVehiclesDict", 
    "_LSVehiclesFilterComponent__onCacheResync", 
    "_itemsCache", 
    "_lsCtrl", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent._LSVehiclesFilterComponent__createVehiclesDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent._LSVehiclesFilterComponent__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA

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

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Ballistics and Shells, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

## Relationships

- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.criteria (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.vehicles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.vehicles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent._LSVehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.criteria (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent._LSVehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.NONE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.SHELL (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.SECRET (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.BADGE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.ALL (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component - **IMPORTS** -> Event (Runtime module namespace reference)