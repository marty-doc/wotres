# gui.impl.lobby.vehicle_hub.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_hub.states
- **Objects:** 225
- **Updated:** 2026-12-02 11:14:06

## Objects

### gui.impl.lobby.vehicle_hub.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_hub/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "ArmorState", 
    "BigWorld", 
    "BlueprintState", 
    "CachedBlur", 
    "CallbackDelayer", 
    "EVENT_BUS_SCOPE", 
    "EntryState", 
    "EventsHandler", 
    "IHangarSpace", 
    "IItemsCache", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "ModulesState", 
    "OverviewState", 
    "PostProgressionCompletion", 
    "R", 
    "SFViewLobbyState", 
    "StateFlags", 
    "StatsState", 
    "SubScopeSubLayerState", 
    "SubhangarStateGroupConfig", 
    "SubhangarStateGroupConfigProvider", 
    "SubhangarStateGroups", 
    "TransitionType", 
    "VH_SOUND_SPACE", 
    "VIEW_ALIAS", 
    "VehSkillTreeInitialState", 
    "VehSkillTreeModel", 
    "VehSkillTreePrestigeState", 
    "VehSkillTreeProgressionState", 
    "VehSkillTreeState", 
    "VehicleHubCameraMover", 
    "VehicleHubState", 
    "VehicleHubViewModel", 
    "ViewKey", 
    "ViewSoundExtension", 
    "WeakMethodProxy", 
    "_CAMERA_TRANSITION_DURATION", 
    "_LoadingState", 
    "_TANK_SIZE_LOWER_BOUNDS", 
    "_VehSkillTreeSubStateBase", 
    "_VehicleHubChildState", 
    "_logger", 
    "absolute_import", 
    "armorInspectorConfigSchema", 
    "backport", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "hangarVehicleAABB", 
    "logging", 
    "math", 
    "registerStates", 
    "registerTransitions", 
    "selectItemByTankSize", 
    "showBrowserOverlayView", 
    "showHangar", 
    "typing", 
    "updateViewedItems"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.ArmorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_showVideo", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.ArmorState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.ArmorState"
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.ArmorState._showVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.ArmorState"
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.ArmorState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.ArmorState"
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.BlueprintState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.BlueprintState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.BlueprintState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.BlueprintState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.BlueprintState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.BlueprintState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.BlueprintState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.BlueprintState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.BlueprintState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.BlueprintState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.BlueprintState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.CachedBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.CachedBlur._CachedBlur__updateRects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CachedBlur"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.CachedBlur.addRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CachedBlur"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.CachedBlur.changeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CachedBlur"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.CachedBlur.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CachedBlur"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.states.CachedBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CachedBlur"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.CachedBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CachedBlur"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.CachedBlur.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CachedBlur"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.CachedBlur.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CachedBlur"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.CachedBlur.removeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CachedBlur"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Timers and Scheduling

### gui.impl.lobby.vehicle_hub.states.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Timers and Scheduling

### gui.impl.lobby.vehicle_hub.states.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Timers and Scheduling

### gui.impl.lobby.vehicle_hub.states.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Timers and Scheduling

### gui.impl.lobby.vehicle_hub.states.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, User Interface

### gui.impl.lobby.vehicle_hub.states.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Timers and Scheduling

### gui.impl.lobby.vehicle_hub.states.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Timers and Scheduling

### gui.impl.lobby.vehicle_hub.states.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.EntryState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.EntryState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.EntryState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.EventsHandler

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

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.vehicle_hub.states.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.EventsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.vehicle_hub.states.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.EventsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.vehicle_hub.states.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.vehicle_hub.states.IHangarSpace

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

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, User Interface

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.states.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.IItemsCache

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

### gui.impl.lobby.vehicle_hub.states.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Damage and Destruction, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.LobbyStateDescription"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.LobbyStateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.ModulesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_onEntered", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.ModulesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.ModulesState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.ModulesState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.ModulesState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.ModulesState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.ModulesState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.OverviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.OverviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.OverviewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.PostProgressionCompletion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EMPTY", 
    "FULL", 
    "PARTIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.states.PostProgressionCompletion._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.PostProgressionCompletion"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.states.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.states.SFViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.StatsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_onEntered", 
    "_onExited"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.StatsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.StatsState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.StatsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.StatsState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.StatsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.StatsState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.SubhangarStateGroupConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.states.SubhangarStateGroupConfigProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.SubhangarStateGroupConfigProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.states.SubhangarStateGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "Comp7PostBattleCommon", 
    "Comp7PostBattleDefeat", 
    "Comp7PostBattleLarge", 
    "Comp7PostBattleMedium", 
    "Comp7PostBattleSmall", 
    "Comp7PostBattleVictory", 
    "Customization", 
    "PersonalMissions", 
    "PetDenStorage", 
    "PostBattleCommon", 
    "PostBattleDefeat", 
    "PostBattleLarge", 
    "PostBattleMedium", 
    "PostBattleSmall", 
    "PostBattleVictory", 
    "VehicleHub", 
    "VehicleHubArmorLargeTank", 
    "VehicleHubArmorMediumTank", 
    "VehicleHubArmorSmallTank", 
    "VehicleHubModulesLargeTank", 
    "VehicleHubModulesMediumTank", 
    "VehicleHubModulesSmallTank", 
    "VehicleHubOverviewLargeTank", 
    "VehicleHubOverviewMediumTank", 
    "VehicleHubOverviewSmallTank", 
    "VehicleHubStatsLargeTank", 
    "VehicleHubStatsMediumTank", 
    "VehicleHubStatsSmallTank", 
    "VehicleHubUpgradesLargeTank", 
    "VehicleHubUpgradesMediumTank", 
    "VehicleHubUpgradesSmallTank", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.SubhangarStateGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.SubhangarStateGroups"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.TransitionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.TransitionType._member_type_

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
  "owner_class": "gui.impl.lobby.vehicle_hub.states.TransitionType"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.vehicle_hub.states.VH_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeInitialState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_VehSkillTreeInitialState__itemsCache", 
    "_onEntered"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeInitialState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeInitialState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeInitialState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeInitialState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "INITIAL", 
    "PRESTIGE", 
    "TREE", 
    "_initialize", 
    "getLocationId", 
    "getPrestigeType", 
    "getRewardScreenType", 
    "getTreeType", 
    "prestige", 
    "rewardScreen", 
    "setLocationId", 
    "tree"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.getLocationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.getPrestigeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.getRewardScreenType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Crew and Skills, Progression and Economy

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.getTreeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.prestige

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.rewardScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Crew and Skills, Progression and Economy

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.setLocationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.tree

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreePrestigeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "SUB_TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreePrestigeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreePrestigeState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreePrestigeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreePrestigeState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "SUB_TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeProgressionState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeProgressionState"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeProgressionState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeProgressionState"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehSkillTreeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehSkillTreeState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubCameraMover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehicleHubCameraMover__hangarSpace", 
    "moveCamera"
  ], 
  "bases": [
    "gui.subhangar.subhangar_state_groups.CameraMover"
  ]
}

**Additional Topics:** Camera and View, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubCameraMover.moveCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraManager, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubCameraMover"
}

**Additional Topics:** Camera and View, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_VehicleHubState__hangarSpace", 
    "_VehicleHubState__itemsCache", 
    "_VehicleHubState__onSpaceChanged", 
    "_VehicleHubState__setupTankTransformation", 
    "_VehicleHubState__soundExtension", 
    "_getEvents", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "cameraMover", 
    "getSubhangarStateGroupConfig", 
    "goTo", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState._VehicleHubState__onSpaceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState._VehicleHubState__setupTankTransformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.vehicle_hub.states.VehicleHubState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState.cameraMover

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** Camera and View, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vhCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ARMOR", 
    "MODULES", 
    "OVERVIEW", 
    "STATS", 
    "VEH_SKILL_TREE", 
    "_initialize", 
    "armorModel", 
    "comparisonModel", 
    "getArmorModelType", 
    "getComparisonModelType", 
    "getMenuItems", 
    "getMenuItemsType", 
    "getModulesModelType", 
    "getOverviewModelType", 
    "getResearchPurchaseModelType", 
    "getRouterType", 
    "getStatsModelType", 
    "getVehSkillTreeModelType", 
    "getVehicleInfoModelType", 
    "modulesModel", 
    "onMouseOver3dScene", 
    "onMoveSpace", 
    "onResize", 
    "overviewModel", 
    "researchPurchaseModel", 
    "router", 
    "setMenuItems", 
    "statsModel", 
    "vehSkillTreeModel", 
    "vehicleInfoModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.armorModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Armor and Protection, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.comparisonModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getArmorModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Armor and Protection, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getComparisonModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getMenuItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getModulesModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getOverviewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getResearchPurchaseModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getStatsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getVehSkillTreeModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Crew and Skills, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getVehicleInfoModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Vehicles, Battle Modes and Scenarios

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.modulesModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.overviewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.researchPurchaseModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.setMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.statsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.vehSkillTreeModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Crew and Skills, Vehicles

### gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.vehicleInfoModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel"
}

**Additional Topics:** User Interface, Vehicles, Battle Modes and Scenarios

### gui.impl.lobby.vehicle_hub.states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.ViewSoundExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ViewSoundExtension__commonSoundManagers", 
    "destroySoundManager", 
    "initSoundManager", 
    "soundManager", 
    "startSoundSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Sound and Audio, Vehicles

### gui.impl.lobby.vehicle_hub.states.ViewSoundExtension.destroySoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface, Damage and Destruction, Vehicles

### gui.impl.lobby.vehicle_hub.states.ViewSoundExtension.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.ViewSoundExtension.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.ViewSoundExtension.startSoundSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states.ViewSoundExtension"
}

**Additional Topics:** User Interface, Sound and Audio, Vehicles

### gui.impl.lobby.vehicle_hub.states.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._CAMERA_TRANSITION_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Camera and View, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._LoadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "_LoadingState__navigateBackWhenAABBAvailable", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._LoadingState._LoadingState__navigateBackWhenAABBAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states._LoadingState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._LoadingState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states._LoadingState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._LoadingState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states._LoadingState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._LoadingState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states._LoadingState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._LoadingState.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states._LoadingState"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._VehicleHubChildState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "TAB_NAME", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_VehicleHubChildState__hangarSpace", 
    "_onEntered", 
    "getNavigationDescription", 
    "getSubhangarStateGroupConfig", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._VehicleHubChildState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._VehicleHubChildState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._VehicleHubChildState.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.states._VehicleHubChildState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### gui.impl.lobby.vehicle_hub.states.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.hangarVehicleAABB

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.selectItemByTankSize

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.vehicle_hub.states.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.states.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.states.updateViewedItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehIntCD=, vehicle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.vehicle_hub.states.VehSkillTreeInitialState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeInitialState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeInitialState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeInitialState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeInitialState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.states - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.states.BlueprintState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.BlueprintState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.BlueprintState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.BlueprintState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.BlueprintState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.BlueprintState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.BlueprintState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.BlueprintState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.BlueprintState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.BlueprintState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.BlueprintState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeState.registerStates (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states - **IMPORTS** -> math (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.states.ModulesState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.ModulesState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.ModulesState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.ModulesState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.ModulesState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.ModulesState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.ModulesState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.ViewSoundExtension - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.ViewSoundExtension - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.ViewSoundExtension - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.ViewSoundExtension - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.ViewSoundExtension - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.ViewSoundExtension.soundManager (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.TransitionType - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.TransitionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.getPrestigeType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.prestige (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.rewardScreen (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.getRewardScreenType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.getTreeType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.tree (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.setLocationId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeModel.getLocationId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states._LoadingState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states._LoadingState - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states._LoadingState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states._LoadingState.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states._LoadingState._LoadingState__navigateBackWhenAABBAvailable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states._LoadingState._onExited (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states._LoadingState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.states.EntryState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.EntryState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.EntryState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.SubhangarStateGroupConfigProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.SubhangarStateGroupConfigProvider - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.PostProgressionCompletion - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.PostProgressionCompletion - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.PostProgressionCompletion._member_type_ (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.StatsState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.StatsState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.StatsState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.StatsState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.StatsState._onExited (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.StatsState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.StatsState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.vehicle_hub.states.VehicleHubCameraMover - **INHERITS** -> gui.subhangar.subhangar_state_groups.CameraMover (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehicleHubCameraMover - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubCameraMover.moveCamera (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreePrestigeState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreePrestigeState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreePrestigeState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreePrestigeState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreePrestigeState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.SubhangarStateGroupConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getComparisonModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.researchPurchaseModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getStatsModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.overviewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getMenuItemsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getArmorModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.vehSkillTreeModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getModulesModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.modulesModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.vehicleInfoModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.armorModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.statsModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getMenuItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.comparisonModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getResearchPurchaseModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.setMenuItems (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getVehicleInfoModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getOverviewModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.router (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubViewModel.getVehSkillTreeModelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CallbackDelayer.destroy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.OverviewState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.OverviewState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.OverviewState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeProgressionState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeProgressionState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehSkillTreeProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehSkillTreeProgressionState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CachedBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.states.SubhangarStateGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.SubhangarStateGroups - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.SubhangarStateGroups._member_type_ (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.ArmorState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.ArmorState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.ArmorState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.ArmorState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.ArmorState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.ArmorState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.ArmorState._showVideo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.vehicle_hub.states._VehicleHubChildState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states._VehicleHubChildState - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states._VehicleHubChildState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states._VehicleHubChildState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states._VehicleHubChildState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states._VehicleHubChildState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.states.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState._VehicleHubState__setupTankTransformation (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState._VehicleHubState__onSpaceChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState.cameraMover (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState.registerStates (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState._onExited (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState.goTo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.states.VehicleHubState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.states.VehicleHubState._onEntered (Runtime class dictionary)