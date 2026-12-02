# gui.game_control.hangar_switch_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.hangar_switch_controller
- **Objects:** 92
- **Updated:** 2026-12-02 11:05:20

## Objects

### gui.game_control.hangar_switch_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/hangar_switch_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_HANGAR_SCENE", 
    "DefaultHangarSpaceConfig", 
    "EVENT_BUS_SCOPE", 
    "ErrorFlags", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "HangarSpaceSwitchController", 
    "IGlobalListener", 
    "IHangarSpace", 
    "IHangarSpaceReloader", 
    "IHangarSpaceSwitchController", 
    "ResMgr", 
    "SERVER_CMD_CHANGE_HANGAR", 
    "SERVER_CMD_CHANGE_HANGAR_ALT", 
    "SERVER_CMD_CHANGE_HANGAR_PREM", 
    "SceneSpaceConfig", 
    "SoftException", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_clientHangarSpaceOverride", 
    "g_eventBus", 
    "g_playerEvents", 
    "getDefaultHangarPath", 
    "getHangarFullVisibilityMask", 
    "json", 
    "logging", 
    "nextTick"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.DEFAULT_HANGAR_SCENE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

DEFAULT

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "discardSpaceIdOverride", 
    "discardVisibilityMaskOverride", 
    "getHangarSpaceId", 
    "getVisibilityMask", 
    "setSpaceIdOverride", 
    "setVisibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.discardSpaceIdOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.discardVisibilityMaskOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.getHangarSpaceId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.getVisibilityMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.setSpaceIdOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, newId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.setVisibilityMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, visibilityMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.ErrorFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALREADY_PROCESSING_RELOAD", 
    "DUPLICATE_REQUEST", 
    "HANGAR_NOT_READY", 
    "INVALID_NAME", 
    "NONE", 
    "SPACE_PATH_NOT_INITED", 
    "WAITING_FOR_SPACE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.FUNCTIONAL_FLAG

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_clear", 
    "_delayedProcessChange", 
    "_onEventNotificationsChanged", 
    "_onSpaceCreatedCallback", 
    "_readHangarSceneSpaceSettings", 
    "fini", 
    "hangarSpace", 
    "hangarSpaceReloader", 
    "hangarSpaceUpdate", 
    "init", 
    "lockHangarOverride", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "processPossibleSceneChange"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHangarSpaceSwitchController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._delayedProcessChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._onEventNotificationsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._onSpaceCreatedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._readHangarSceneSpaceSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.hangarSpaceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.lockHangarOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.processPossibleSceneChange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.HangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.hangar_switch_controller.IGlobalListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.hangar_switch_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.hangar_switch_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

### gui.game_control.hangar_switch_controller.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.game_control.hangar_switch_controller.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.hangar_switch_controller.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.game_control.hangar_switch_controller.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.hangar_switch_controller.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.hangar_switch_controller.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.hangar_switch_controller.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.hangar_switch_controller.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.game_control.hangar_switch_controller.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.hangar_switch_controller.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.hangar_switch_controller.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpaceReloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "changeHangarSpace", 
    "destroy", 
    "hangarSpacePath", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpaceReloader.changeHangarSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpaceReloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpaceReloader.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpaceReloader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.hangar_switch_controller.IHangarSpaceReloader.hangarSpacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpaceReloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, User Interface

### gui.game_control.hangar_switch_controller.IHangarSpaceReloader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpaceReloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController.hangarSpaceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController.lockHangarOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.SERVER_CMD_CHANGE_HANGAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cmd_change_hangar

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.SERVER_CMD_CHANGE_HANGAR_ALT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cmd_change_hangar_alt

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.SERVER_CMD_CHANGE_HANGAR_PREM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cmd_change_hangar_prem

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.SceneSpaceConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "discardSpaceIdOverride", 
    "discardVisibilityMaskOverride", 
    "getHangarSpaceId", 
    "getVisibilityMask", 
    "setSpaceIdOverride", 
    "setVisibilityMask", 
    "waitingBackground", 
    "waitingMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.discardSpaceIdOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.discardVisibilityMaskOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.getHangarSpaceId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.getVisibilityMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.setSpaceIdOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.setVisibilityMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibilityMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.waitingBackground

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.hangar_switch_controller.SceneSpaceConfig.waitingMessage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_switch_controller.SceneSpaceConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.hangar_switch_controller.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.game_control.hangar_switch_controller._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.game_control.hangar_switch_controller.g_clientHangarSpaceOverride

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.ClientHangarSpace._ClientHangarSpacePathOverride"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.getDefaultHangarPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isPremium)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.getHangarFullVisibilityMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spacePath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.hangar_switch_controller.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Timers and Scheduling

## Relationships

- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **INHERITS** -> skeletons.gui.game_control.IHangarSpaceSwitchController (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._clear (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.fini (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onDisconnected (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onLobbyInited (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._readHangarSceneSpaceSettings (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.processPossibleSceneChange (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.init (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._onSpaceCreatedCallback (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._delayedProcessChange (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.HangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.HangarSpaceSwitchController._onEventNotificationsChanged (Runtime class dictionary)
- gui.game_control.hangar_switch_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientHangarSpace._ClientHangarSpacePathOverride (Instance found in module global namespace)
- gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.hangar_switch_controller.IHangarSpaceReloader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IHangarSpaceReloader - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpaceReloader.init (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpaceReloader - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpaceReloader.changeHangarSpace (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpaceReloader - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpaceReloader.destroy (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpaceReloader - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.IHangarSpaceReloader.hangarSpacePath (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.hangar_switch_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.hangar_switch_controller.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.setVisibilityMask (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.getVisibilityMask (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.clear (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.setSpaceIdOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.discardVisibilityMaskOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.getHangarSpaceId (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.DefaultHangarSpaceConfig.discardSpaceIdOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.hangar_switch_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.hangar_switch_controller - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.game_control.hangar_switch_controller.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.ErrorFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_switch_controller - **IMPORTS** -> json (Runtime module namespace reference)
- gui.game_control.hangar_switch_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.hangar_switch_controller.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.IHangarSpace.space (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.init (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.destroy (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.IHangarSpace.isPremium (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.IHangarSpace.spaceID (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.IHangarSpace.spacePath (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.IHangarSpace.inited (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.game_control.hangar_switch_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.SceneSpaceConfig.setVisibilityMask (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.SceneSpaceConfig.getVisibilityMask (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.SceneSpaceConfig.getHangarSpaceId (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.SceneSpaceConfig.waitingBackground (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.SceneSpaceConfig.setSpaceIdOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig - **DECLARES_PROPERTY** -> gui.game_control.hangar_switch_controller.SceneSpaceConfig.waitingMessage (Runtime property descriptor)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.SceneSpaceConfig.discardVisibilityMaskOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.SceneSpaceConfig - **DECLARES_METHOD** -> gui.game_control.hangar_switch_controller.SceneSpaceConfig.discardSpaceIdOverride (Runtime class dictionary)
- gui.game_control.hangar_switch_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_switch_controller - **IMPORTS** -> Event (Runtime module namespace reference)