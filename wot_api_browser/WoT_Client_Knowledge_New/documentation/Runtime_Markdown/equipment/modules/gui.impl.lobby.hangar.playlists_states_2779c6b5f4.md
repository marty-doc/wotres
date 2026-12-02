# gui.impl.lobby.hangar.playlists_states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.playlists_states
- **Objects:** 152
- **Updated:** 2026-12-02 11:12:07

## Objects

### gui.impl.lobby.hangar.playlists_states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/playlists_states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "AllVehiclesState", 
    "AsyncEvent", 
    "AsyncReturn", 
    "BrokenPromiseError", 
    "CommonBattleQueueState", 
    "EVENT_BUS_SCOPE", 
    "EditVehiclePlaylistsState", 
    "Enum", 
    "EventsHandler", 
    "HangarState", 
    "IBlurController", 
    "IHangarSpace", 
    "IVehiclePlaylistsController", 
    "ImmediateSceneBlurConfig", 
    "LobbyState", 
    "LobbyStateDescription", 
    "NavigationEvent", 
    "PLAY_LISTS_SOUND_SPACE", 
    "PlaylistState", 
    "R", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "TopScopeTopLayerState", 
    "ViewSoundExtension", 
    "WeakMethodProxy", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "deepcopy", 
    "dependency", 
    "events", 
    "generateVehiclePlayListClasses", 
    "logging", 
    "registerStates", 
    "showSaveBeforeLeavePlaylistDialog", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.AllVehiclesState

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
    "gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.AllVehiclesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AllVehiclesState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.AsyncEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.AsyncEvent._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.AsyncEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.AsyncEvent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, User Interface

### gui.impl.lobby.hangar.playlists_states.AsyncEvent.is_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.AsyncEvent.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.AsyncEvent.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState"
}

**Additional Topics:** User Interface, Battle Logic, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.hangar.playlists_states.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "STATE_ID", 
    "_EditVehiclePlaylistsState__RESTRICTED_EVENTS", 
    "_EditVehiclePlaylistsState__blurCtrl", 
    "_EditVehiclePlaylistsState__handleRestrictedEvent", 
    "_EditVehiclePlaylistsState__handleSwitchEnableFeature", 
    "_EditVehiclePlaylistsState__hangarSpace", 
    "_EditVehiclePlaylistsState__preventTransition", 
    "_EditVehiclePlaylistsState__soundExtension", 
    "_EditVehiclePlaylistsState__vehiclePlaylistsCtrl", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_VEHICLE_PLAYLISTS_BLUR_SETTINGS_KEY", 
    "_getEvents", 
    "_getRestrictions", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._EditVehiclePlaylistsState__preventTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.Enum"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.Enum"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.EventsHandler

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

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.hangar.playlists_states.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EventsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.hangar.playlists_states.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EventsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.hangar.playlists_states.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.hangar.playlists_states.HangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.HangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.HangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.HangarState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IBlurController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IBlurController.createBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IBlurController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IBlurController.getSettingsByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IBlurController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.playlists_states.IHangarSpace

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, User Interface

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "clearModifiedPlaylist", 
    "createPlaylist", 
    "deletePlaylist", 
    "discardModifiedPlaylist", 
    "generateId", 
    "getPlaylistDataByID", 
    "getSelectedID", 
    "initPlayLists", 
    "isEnabled", 
    "isModifiedPlaylistChanged", 
    "iterPlaylists", 
    "onDirtyClean", 
    "onEnabledStatusChanged", 
    "onModifiedPlaylistDiscarded", 
    "onPlaylistSaved", 
    "saveModifiedPlaylist", 
    "setInitialModifiedPlaylist", 
    "setModifiedPlaylistChanged", 
    "setSelectedID", 
    "simplePlayListParser", 
    "updateModifiedPlaylist"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.clearModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.createPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.deletePlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.discardModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.generateId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.getPlaylistDataByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.initPlayLists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.iterPlaylists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.saveModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isChanged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.simplePlayListParser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pStrData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.updateModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.ImmediateSceneBlurConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.playlists_states.ImmediateSceneBlurConfig.BLUR_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.ImmediateSceneBlurConfig"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.playlists_states.LobbyState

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Damage and Destruction, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyStateDescription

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyStateDescription"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.NavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent", 
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.PLAY_LISTS_SOUND_SPACE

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
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.PlaylistState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EXISTING", 
    "NEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.PlaylistState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.PlaylistState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.playlists_states.StateFlags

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.ViewSoundExtension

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

**Additional Topics:** User Interface, Sound and Audio, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.destroySoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface, Damage and Destruction, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.startSoundSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.ViewSoundExtension"
}

**Additional Topics:** User Interface, Sound and Audio, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.WeakMethodProxy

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states._logger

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

**Additional Topics:** User Interface, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.hangar.playlists_states.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.generateVehiclePlayListClasses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parentStateCls=<class 'gui.impl.lobby.hangar.base.proto_states.GeneratedHangarState'>, parentAllVehicleStateCls=<class 'gui.impl.lobby.hangar.base.proto_states.GeneratedAllVehiclesState'>, parentLobbyState=<class 'gui.lobby_state_machine.states.LobbyState'>)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.playlists_states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.showSaveBeforeLeavePlaylistDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.playlists_states.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.playlists_states.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.HangarState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.HangarState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.HangarState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.HangarState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.HangarState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.HangarState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.HangarState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.playlists_states - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.hangar.playlists_states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._EditVehiclePlaylistsState__preventTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.PlaylistState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.PlaylistState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.PlaylistState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.NavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.NavigationEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.playlists_states.ViewSoundExtension - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.ViewSoundExtension - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.ViewSoundExtension - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.ViewSoundExtension - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.ViewSoundExtension - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.soundManager (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.Enum - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.Enum - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IBlurController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.IBlurController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IBlurController.createBlur (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IBlurController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IBlurController.getSettingsByAlias (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.ImmediateSceneBlurConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.ImmediateSceneBlurConfig - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.ImmediateSceneBlurConfig.BLUR_CLS (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.AsyncEvent.set (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.AsyncEvent.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.AsyncEvent._cancel (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.AsyncEvent.is_set (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.AsyncEvent.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.AsyncEvent.wait (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.playlists_states.AllVehiclesState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.AllVehiclesState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.AllVehiclesState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.playlists_states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.playlists_states.LobbyState._onEntered (Runtime class dictionary)