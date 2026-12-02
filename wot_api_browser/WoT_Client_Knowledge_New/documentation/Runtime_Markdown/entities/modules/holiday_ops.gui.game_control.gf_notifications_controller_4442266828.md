# holiday_ops.gui.game_control.gf_notifications_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/holiday_ops.gui.game_control.gf_notifications_controller
- **Objects:** 58
- **Updated:** 2026-12-02 11:18:31

## Objects

### holiday_ops.gui.game_control.gf_notifications_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/game_control/gf_notifications_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "GFNotificationsController", 
    "IGFNotificationsController", 
    "IGlobalListener", 
    "IHangarSpace", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "g_prbLoader", 
    "logging", 
    "partial"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.FUNCTIONAL_FLAG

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_GFNotificationsController__clear", 
    "_GFNotificationsController__doSelectRandomPrb", 
    "_GFNotificationsController__hangarSpace", 
    "_GFNotificationsController__tryCallAction", 
    "fini", 
    "onAvatarBecomePlayer", 
    "onDequeued", 
    "onDisconnected", 
    "onEnqueued", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "selectRandomBattle"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.IGFNotificationsController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController._GFNotificationsController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController._GFNotificationsController__doSelectRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController._GFNotificationsController__tryCallAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IGFNotificationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onBattleQueueStateUpdated", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IGFNotificationsController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IGFNotificationsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.gf_notifications_controller.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.PrbAction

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### holiday_ops.gui.game_control.gf_notifications_controller.partial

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

## Relationships

- holiday_ops.gui.game_control.gf_notifications_controller.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **INHERITS** -> holiday_ops.skeletons.game_control.IGFNotificationsController (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController._GFNotificationsController__doSelectRandomPrb (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onEnqueued (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController._GFNotificationsController__clear (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController._GFNotificationsController__tryCallAction (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.selectRandomBattle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onDequeued (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGFNotificationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGFNotificationsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IGFNotificationsController.selectRandomBattle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.game_control.gf_notifications_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.gui.game_control.gf_notifications_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- holiday_ops.gui.game_control.gf_notifications_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- holiday_ops.gui.game_control.gf_notifications_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)