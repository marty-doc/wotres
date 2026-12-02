# open_bundle.helpers.switch_hangar_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.helpers.switch_hangar_helper
- **Objects:** 48
- **Updated:** 2026-12-02 11:22:22

## Objects

### open_bundle.helpers.switch_hangar_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/helpers/switch_hangar_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "FUNCTIONAL_FLAG", 
    "IGlobalListener", 
    "IHangarSpace", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "SwitchHangarHelper", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus"
  ]
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Hangar and Garage

### open_bundle.helpers.switch_hangar_helper.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Hangar and Garage

### open_bundle.helpers.switch_hangar_helper.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IGlobalListener"
}

**Additional Topics:** Events and Handlers, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IGlobalListener"
}

**Additional Topics:** Events and Handlers, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Hangar and Garage

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Store and Purchases, Hangar and Garage

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases, Vehicles

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Store and Purchases, Hangar and Garage

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases, Vehicles

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases, Vehicles

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** File System and Packages, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases, Vehicles

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases, Vehicles

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases, Vehicles

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Vehicles, Hangar and Garage, Python API and Object Model, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases, Vehicles

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.switch_hangar_helper.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SwitchHangarHelper__hangarSpace", 
    "_SwitchHangarHelper__tryCallAction", 
    "isRandomPrbActive", 
    "onPrbEntitySwitched", 
    "selectRandomBattle", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper._SwitchHangarHelper__tryCallAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper"
}

**Additional Topics:** Client-Server Communication, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.isRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper"
}

**Additional Topics:** Battle Logic, Hangar and Garage, Store and Purchases

### open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

## Relationships

- open_bundle.helpers.switch_hangar_helper.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.isRandomPrbActive (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.stop (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.onPrbEntitySwitched (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper._SwitchHangarHelper__tryCallAction (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.SwitchHangarHelper.selectRandomBattle (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- open_bundle.helpers.switch_hangar_helper - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.getAnchorParams (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_PROPERTY** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.isModelLoaded (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.removeVehicle (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_PROPERTY** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.visibilityMask (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_PROPERTY** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.space (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.init (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.refreshSpace (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.destroy (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_PROPERTY** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.isPremium (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_PROPERTY** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_PROPERTY** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.spaceInited (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_PROPERTY** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_PROPERTY** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.spaceID (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_PROPERTY** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.spacePath (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.spaceLoading (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_PROPERTY** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.inited (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_PROPERTY** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.videoCameraController (Runtime property descriptor)
- open_bundle.helpers.switch_hangar_helper.IHangarSpace - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IHangarSpace.updateVehicle (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IGlobalListener.startGlobalListening (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.IGlobalListener - **DECLARES_METHOD** -> open_bundle.helpers.switch_hangar_helper.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- open_bundle.helpers.switch_hangar_helper.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.switch_hangar_helper.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)