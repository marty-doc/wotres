# holiday_ops.gui.impl.lobby.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.states
- **Objects:** 350
- **Updated:** 2026-12-02 11:19:29

## Objects

### holiday_ops.gui.impl.lobby.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 120, 
  "attribute_names": [
    "AssignmentsState", 
    "BaseState", 
    "CGF", 
    "CHALLENGE_TAB_TO_CAMERA_OBJ", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "ChallengeState", 
    "ChallengeTabState", 
    "ClientSelectableCameraObject", 
    "Collection1State", 
    "Collection2State", 
    "Collection3State", 
    "Collection4State", 
    "Collection5State", 
    "CollectionEntryState", 
    "CollectionState", 
    "EVENT_BUS_SCOPE", 
    "EntryState", 
    "FRIEND_GLADE_TAB_TO_OBJECTS", 
    "FRIEND_STATES_BY_OBJECT", 
    "FriendChallengeState", 
    "FriendGladeEntryState", 
    "FriendGladeFairState", 
    "FriendGladeFirState", 
    "FriendGladeInstallationState", 
    "FriendGladeResourcesState", 
    "FriendGladeState", 
    "FriendGladeTabState", 
    "FriendGladeTownState", 
    "FriendsState", 
    "GiftMachineState", 
    "GladeEntryState", 
    "GladeFairState", 
    "GladeFirState", 
    "GladeInstallationState", 
    "GladeResourcesState", 
    "GladeState", 
    "GladeTabState", 
    "GladeTownState", 
    "GuestsQuestsTokens", 
    "HOObjects", 
    "HOTabBarChallengeView", 
    "HOWidgetTopMenu", 
    "HangarCameraSystem", 
    "HeadquartersState", 
    "HolidayOps", 
    "HolidayOpsFriendHangarNavigationMixin", 
    "HolidayOpsNavigation", 
    "HolidayOpsNavigationMixin", 
    "HolidayOpsSoundEvents", 
    "HolidayOpsSoundsManager", 
    "HolidayOpsState", 
    "HolidayOpsStylePreviewMixin", 
    "IAppLoader", 
    "IBlurController", 
    "ICelebrityController", 
    "ICelebritySceneController", 
    "IFriendServiceController", 
    "IGiftMachineController", 
    "IHangarSpace", 
    "IHolidayOpsController", 
    "IHolidayOpsTutorialController", 
    "ISettingsCore", 
    "ImmediateSceneBlurConfig", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "MarketplaceState", 
    "MissionProgressTab", 
    "NewYearStorageKeys", 
    "NyTabBarFriendGladeView", 
    "NyTabBarMainView", 
    "NyTabBarMarketplaceView", 
    "PostBattleResultsEntryState", 
    "PreviousCollectionsState", 
    "R", 
    "RewardsState", 
    "STATES_BY_OBJECT", 
    "SackOwnerState", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "SubhangarStateGroupConfigProvider", 
    "SubstateRouter", 
    "TournamentCompletedState", 
    "TournamentState", 
    "TransitionType", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewLobbyState", 
    "_SWITCH_OBJECT_SOUND_EVENTS", 
    "_goToLastViewedTab", 
    "_withoutInstantly", 
    "absolute_import", 
    "backport", 
    "checkSacksBuyingAbility", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "getHolidayOpsSetting", 
    "getLastPathSegment", 
    "getLobbyStateMachine", 
    "getMainMenuName", 
    "holidayOpsNavigationButton", 
    "isHangarState", 
    "partial", 
    "registerStates", 
    "registerTransitions", 
    "setHolidayOpsSetting", 
    "sf_lobby", 
    "showHOGiftMachineLootListView", 
    "showHOInfoViewWindow", 
    "showHangar", 
    "typing", 
    "visitor"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.CameraMovementStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Vehicle Physics and Movement

### holiday_ops.gui.impl.lobby.states.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.states.ChallengeTabState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getObject"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ChallengeTabState.getObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ChallengeTabState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Controls and Input

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.Collection1State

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
    "holiday_ops.gui.impl.lobby.states.CollectionState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.Collection1State._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.Collection1State"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.Collection2State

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
    "holiday_ops.gui.impl.lobby.states.CollectionState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.Collection2State._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.Collection2State"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.Collection4State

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
    "holiday_ops.gui.impl.lobby.states.CollectionState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.Collection4State._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.Collection4State"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.Collection5State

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
    "holiday_ops.gui.impl.lobby.states.CollectionState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.Collection5State._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.Collection5State"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.EntryState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_EntryState__celebrityController", 
    "_EntryState__celebritySceneController", 
    "_EntryState__hoController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.ChallengeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.EntryState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.EntryState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.EntryState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.EntryState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.FriendChallengeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getObject"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin", 
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendChallengeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendChallengeState"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendChallengeState.getObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendChallengeState"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeFairState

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
    "holiday_ops.gui.impl.lobby.states.FriendGladeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeFairState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeFairState"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeFirState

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
    "holiday_ops.gui.impl.lobby.states.FriendGladeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeFirState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeFirState"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeInstallationState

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
    "holiday_ops.gui.impl.lobby.states.FriendGladeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeInstallationState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeInstallationState"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeResourcesState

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
    "holiday_ops.gui.impl.lobby.states.FriendGladeTabState"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeResourcesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeResourcesState"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getObject", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeState"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeState.getObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeState"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeState"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeState"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeTabState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getObject"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin", 
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.FriendGladeTabState.getObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeTabState"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.GiftMachineState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_ID", 
    "_GiftMachineState__giftMachineCtrl", 
    "_GiftMachineState__objectName", 
    "_GiftMachineState__update", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "getObject", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GiftMachineState._GiftMachineState__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GiftMachineState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GiftMachineState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GiftMachineState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GiftMachineState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GiftMachineState.getObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GiftMachineState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeEntryState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_GladeEntryState__hoController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeEntryState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeEntryState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeEntryState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeEntryState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeFairState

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
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeFairState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeFairState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeFirState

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
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeFirState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeFirState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeInstallationState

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
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeInstallationState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeInstallationState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeResourcesState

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
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeResourcesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeResourcesState"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getObject", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeState.getObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeTabState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getObject"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeTabState.getObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeTabState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeTownState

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
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GladeTownState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeTownState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.generateDefaultActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.getGuestCompletedTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.getUIActionIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.isActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.HOObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HOTabBarChallengeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "GUEST_A", 
    "HEADQUARTERS", 
    "SACK_OWNER", 
    "TOURNAMENT", 
    "TOURNAMENT_COMPLETED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HOWidgetTopMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HeadquartersState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.ChallengeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HeadquartersState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HeadquartersState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HeadquartersState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HeadquartersState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getNavigationDescription"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.closeMainViewInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.getCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.getCurrentObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.getNavigationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.onVSEObjectChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.setCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.setObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getNavigationDescription"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ADD_COLOR_FIR", 
    "ADD_TOY_BIG_GARLANDS", 
    "ADD_TOY_KITCHEN_ATTRACTION", 
    "ADD_TOY_KITCHEN_BBQ", 
    "ADD_TOY_KITCHEN_TABLE", 
    "ADD_TOY_SNOWTANK", 
    "ADD_TOY_SNOWTANK_LIGHT", 
    "ADD_TOY_TREE", 
    "ADD_TOY_TREE_DOWN", 
    "ALBUM_SELECT_2018", 
    "ALBUM_SELECT_2018_EXIT", 
    "ALBUM_SELECT_2019", 
    "ALBUM_SELECT_2019_EXIT", 
    "ALBUM_SELECT_2020", 
    "ALBUM_SELECT_2020_EXIT", 
    "ALBUM_SELECT_2021", 
    "ALBUM_SELECT_2021_EXIT", 
    "ALBUM_SELECT_2022", 
    "ALBUM_SELECT_2022_EXIT", 
    "ALBUM_SELECT_2023", 
    "ALBUM_SELECT_2023_EXIT", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_A_EXIT", 
    "CELEBRITY_CAT", 
    "CELEBRITY_CAT_EXIT", 
    "CELEBRITY_EXIT", 
    "CELEBRITY_HQ", 
    "CELEBRITY_HQ_EXIT", 
    "CELEBRITY_SCREEN_REWARD", 
    "CELEBRITY_SCREEN_REWARD_EXIT", 
    "CHALLENGE", 
    "CHALLENGE_EXIT", 
    "CHANGE_CITY_NAME", 
    "CITY_NAME_SELECTING_ENTER", 
    "ENTER_CUSTOM", 
    "FAIR", 
    "FAIR_EXIT", 
    "FRIENDS", 
    "FRIENDS_EXIT", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "GIFT_MACHINE_DEFAULT_TRANSITION", 
    "GIFT_MACHINE_SWITCH", 
    "GLADE", 
    "GLADE_EXIT", 
    "MARKETPLACE", 
    "MARKETPLACE_EXIT", 
    "REMOVE_COLOR_FIR", 
    "REMOVE_SACK_OWNER_EFFECT", 
    "REMOVE_TOY_EFFECT_CIRCLE", 
    "REMOVE_TOY_EFFECT_EXPL", 
    "REMOVE_TOY_EFFECT_SMALL", 
    "RESOURCES", 
    "RESOURCES_EXIT", 
    "REWARDS_LEVELS", 
    "REWARDS_LEVELS_EXIT", 
    "SACK_OWNER", 
    "SACK_OWNER_EXIT", 
    "SIDE_BAR_CLICK", 
    "SNOWTANK", 
    "SNOWTANK_EXIT", 
    "TAB_BAR_CLICK", 
    "TOYS", 
    "TOYS_EXIT", 
    "TRANSITION_CELEBRITY", 
    "TRANSITION_FAIR", 
    "TRANSITION_INSTALLATION", 
    "TRANSITION_RESOURCES", 
    "TRANSITION_TREE", 
    "TREE", 
    "TREE_EXIT", 
    "TUTORIAL_START", 
    "UNDER_SPACE", 
    "UNDER_SPACE_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_HolidayOpsSoundsManager__getCustomStateGroup", 
    "_HolidayOpsSoundsManager__getValueByKey", 
    "_HolidayOpsSoundsManager__playEvent", 
    "_hoController", 
    "clear", 
    "onEnterView", 
    "onExitView", 
    "playEvent", 
    "setEnterViewState", 
    "setFriendHangarState", 
    "setGiftMachineAnimState", 
    "setGiftMachineState", 
    "setHangarFilteredState", 
    "setHangarPlaceFriends", 
    "setOverlayState", 
    "setRTPC", 
    "setState", 
    "setSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.onEnterView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.onExitView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setEnterViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setFriendHangarState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setGiftMachineAnimState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setGiftMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isShop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setHangarFilteredState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setHangarPlaceFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setOverlayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, group, switch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HolidayOpsState__DEFAULT_CAMERAS", 
    "_HolidayOpsState__friendsService", 
    "_HolidayOpsState__handleSelectedEntityUpdated", 
    "_HolidayOpsState__hangarSpace", 
    "_HolidayOpsState__hoController", 
    "_HolidayOpsState__restoreObjectCamera", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getView", 
    "_onEntered", 
    "_onExited", 
    "_switchCameraToTank", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin", 
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._HolidayOpsState__restoreObjectCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._switchCameraToTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.states.HolidayOpsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_onEntered", 
    "registerTransitions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IBlurController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IBlurController.createBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IBlurController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IBlurController.getSettingsByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IBlurController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ICelebrityController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "doActionByCelebActionToken", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onCelebActionTokenUpdated", 
    "onCelebCompletedTokensUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ICelebrityController.doActionByCelebActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ICelebrityController.getAllReceivedTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ICelebrityController.getAllTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ICelebrityController.getCompletedGuestQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.ICelebrityController.isGuestQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.ICelebrityController.isGuestQuestsCompletedFully

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.completedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.completedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.fullyCompletedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.fullyCompletedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.hasNewCompletedQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.isChallengeCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.isInChallengeView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.marathonQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.onEnterChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.onExitChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.quests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.questsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IFriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IGiftMachineController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "canApplyCoin", 
    "canRedButtonPress", 
    "canSkipAnim", 
    "getLootListInfo", 
    "goToBuyState", 
    "isBuyCoinVisited", 
    "isBuyingCoinsAvailable", 
    "isEnable", 
    "isGiftMachineBusy", 
    "machineState", 
    "onBuyStateChanged", 
    "onGoToBuyTokens", 
    "onLootListInfoUpdated", 
    "onLootListInfoWindowStateChanged", 
    "onRedButtonPress", 
    "onRedButtonStateChanged", 
    "onSkipAnimStateChanged", 
    "setInRequestState", 
    "setMachineState", 
    "updateGiftMachineBusyStatus"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.canApplyCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.canRedButtonPress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.canSkipAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.getLootListInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.goToBuyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.isBuyCoinVisited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.isBuyingCoinsAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.isEnable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.isGiftMachineBusy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.machineState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.setInRequestState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInRequest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.setMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.updateGiftMachineBusyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBusy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### holiday_ops.gui.impl.lobby.states.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.states.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.states.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.states.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.gui.impl.lobby.states.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage, Python API and Object Model

### holiday_ops.gui.impl.lobby.states.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.states.ImmediateSceneBlurConfig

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.states.ImmediateSceneBlurConfig.BLUR_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ImmediateSceneBlurConfig"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.states.LobbyStateDescription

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyStateDescription"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.LobbyStateFlags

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.MarketplaceState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "_MarketplaceState__hoController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getObject", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.MarketplaceState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.MarketplaceState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.MarketplaceState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.MarketplaceState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.MarketplaceState.getObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.MarketplaceState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.MarketplaceState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.MarketplaceState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.MarketplaceState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.MarketplaceState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.MissionProgressTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.MissionProgressTabProto"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.MissionProgressTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.MissionProgressTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.MissionProgressTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.MissionProgressTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.MissionProgressTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.MissionProgressTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.MissionProgressTab.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.MissionProgressTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.states.NyTabBarFriendGladeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FAIR", 
    "FIR", 
    "INSTALLATION", 
    "RESOURCES", 
    "TOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.states.NyTabBarMainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FAIR", 
    "FIR", 
    "INSTALLATION", 
    "RESOURCES", 
    "TOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState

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
    "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.PreviousCollectionsState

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
    "holiday_ops.gui.impl.lobby.states.CollectionState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.PreviousCollectionsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.PreviousCollectionsState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.states.SackOwnerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getBackNavigationDescription"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin", 
    "holiday_ops.gui.impl.lobby.states.ChallengeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.SackOwnerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SackOwnerState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.SackOwnerState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SackOwnerState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.SubstateRouter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.TournamentCompletedState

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
    "holiday_ops.gui.impl.lobby.states.TournamentState"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.TournamentCompletedState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.TournamentCompletedState"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.TransitionType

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.TransitionType._member_type_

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
  "owner_class": "holiday_ops.gui.impl.lobby.states.TransitionType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### holiday_ops.gui.impl.lobby.states.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HOLIDAY_OPS", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.VIEW_ALIAS"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ViewLobbyState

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.ViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states._goToLastViewedTab

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entryState, tabName, defaultStateCls, instantly)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states._withoutInstantly

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (params)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.checkSacksBuyingAbility

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.getLastPathSegment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### holiday_ops.gui.impl.lobby.states.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.getMainMenuName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.holidayOpsNavigationButton

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "tooltipBody", 
      "type": "__builtin__.unicode"
    }, 
    {
      "name": "tooltipHeader", 
      "type": "__builtin__.unicode"
    }, 
    {
      "name": "type", 
      "type": "gui.lobby_state_machine.states.Type"
    }, 
    {
      "name": "onMoreInfoRequested", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "label", 
      "type": "__builtin__.unicode"
    }
  ], 
  "class": "gui.lobby_state_machine.states.Info"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.isHangarState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.states.partial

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.setHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.states.showHOInfoViewWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- holiday_ops.gui.impl.lobby.states.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendGladeState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendGladeState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendGladeState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendGladeState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebrityController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.states.FriendGladeResourcesState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.FriendGladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeResourcesState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendGladeResourcesState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.CameraMovementStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states - **EXPOSES_RUNTIME_INSTANCE** -> gui.lobby_state_machine.states.Info (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin.getNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.Collection4State - **INHERITS** -> holiday_ops.gui.impl.lobby.states.CollectionState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.Collection4State - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.Collection4State._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeFirState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeFirState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GladeFirState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeInstallationState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.FriendGladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeInstallationState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendGladeInstallationState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.state (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.setState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsState._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsState._HolidayOpsState__restoreObjectCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsState._switchCameraToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendChallengeState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendChallengeState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendChallengeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendChallengeState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendChallengeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendChallengeState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states - **IMPORTS** -> CGF (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.states.PreviousCollectionsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.CollectionState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.PreviousCollectionsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.PreviousCollectionsState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens - **INHERITS** -> holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HOTabBarChallengeView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.states.Collection1State - **INHERITS** -> holiday_ops.gui.impl.lobby.states.CollectionState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.Collection1State - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.Collection1State._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.states.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.SubstateRouter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.SubstateRouter.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubstateRouter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.SubstateRouter.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubstateRouter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.SubstateRouter.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubstateRouter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.SubstateRouter.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.MarketplaceState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.MarketplaceState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.MarketplaceState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.MarketplaceState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.MarketplaceState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.MarketplaceState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.MarketplaceState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.MarketplaceState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.MarketplaceState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.MarketplaceState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.MarketplaceState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.MissionProgressTab - **INHERITS** -> gui.impl.lobby.battle_results.states.MissionProgressTabProto (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.MissionProgressTab - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.MissionProgressTab.loadingState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.MissionProgressTab - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.MissionProgressTab.entryState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.MissionProgressTab - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.MissionProgressTab.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.MissionProgressTab - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.MissionProgressTab._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GladeState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GladeState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GladeState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GladeState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.Collection5State - **INHERITS** -> holiday_ops.gui.impl.lobby.states.CollectionState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.Collection5State - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.Collection5State._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.NyTabBarFriendGladeView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeFairState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeFairState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GladeFairState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.EntryState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.ChallengeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.EntryState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.EntryState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.EntryState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.EntryState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.VIEW_ALIAS - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.VIEW_ALIAS._const_type (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeFairState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.FriendGladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeFairState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendGladeFairState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HOObjects - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TournamentCompletedState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.TournamentState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.TournamentCompletedState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.TournamentCompletedState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeTabState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeTabState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeTabState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendGladeTabState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.Collection2State - **INHERITS** -> holiday_ops.gui.impl.lobby.states.CollectionState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.Collection2State - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.Collection2State._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeResourcesState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeResourcesState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GladeResourcesState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IBlurController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IBlurController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IBlurController.createBlur (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IBlurController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IBlurController.getSettingsByAlias (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ImmediateSceneBlurConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ImmediateSceneBlurConfig - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ImmediateSceneBlurConfig.BLUR_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeTabState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeTabState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GladeTabState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.LobbyStateDescription - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyStateDescription.Info (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GiftMachineState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GiftMachineState.getNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GiftMachineState._GiftMachineState__update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GiftMachineState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GiftMachineState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GiftMachineState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GiftMachineState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GiftMachineState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.NyTabBarMainView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HeadquartersState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.ChallengeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HeadquartersState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HeadquartersState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HeadquartersState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HeadquartersState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeTownState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeTownState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GladeTownState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin.getNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.states.ViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ViewLobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ViewLobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ViewLobbyState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SackOwnerState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.SackOwnerState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.ChallengeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.SackOwnerState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.SackOwnerState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SackOwnerState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.SackOwnerState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeEntryState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeEntryState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GladeEntryState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeEntryState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GladeEntryState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ChallengeTabState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ChallengeTabState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ChallengeTabState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeFirState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.FriendGladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeFirState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendGladeFirState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.TransitionType - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.TransitionType._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.isBuyingCoinsAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.canRedButtonPress (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.setMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.isEnable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.isGiftMachineBusy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.getLootListInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.machineState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.setInRequestState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.canSkipAnim (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.goToBuyState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.canApplyCoin (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.updateGiftMachineBusyStatus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IGiftMachineController.isBuyCoinVisited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.onVSEObjectChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HOWidgetTopMenu - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeInstallationState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeInstallationState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.GladeInstallationState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendsState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendsState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubhangarStateGroupConfigProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.SubhangarStateGroupConfigProvider - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.NyTabBarMarketplaceView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.CollectionEntryState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.CollectionEntryState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.CollectionEntryState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.states.NewYearStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeEntryState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.FriendGladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeEntryState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendGladeEntryState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeEntryState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendGladeEntryState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TournamentState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.ChallengeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.TournamentState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.TournamentState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TournamentState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.TournamentState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TournamentState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.TournamentState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TournamentState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.TournamentState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TournamentState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.TournamentState.switchBlur (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TournamentState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.TournamentState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.getMachine (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.serializeParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.makeTransition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.getViewKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.compareParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.goTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.goBack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.addGuardTransition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState.parentOf (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.LobbyState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.resetCameraToObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.markNameSelected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.moveCameraToOverview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.canStartTutorial (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.startIntro (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.moveCameraToTop (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.inProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ChallengeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ChallengeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ChallengeState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ChallengeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ChallengeState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ChallengeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ChallengeState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ChallengeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.ChallengeState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.CollectionState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.CollectionState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.CollectionState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.setMinDist (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.activateCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.cameraExists (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.moveCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.tick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.switchToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.RewardsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.RewardsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.RewardsState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeTownState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.FriendGladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeTownState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.FriendGladeTownState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.AssignmentsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.AssignmentsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.ChallengeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.AssignmentsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.AssignmentsState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.AssignmentsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.AssignmentsState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.changeSpace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.getWaitingWorker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.createBattle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.switchAccountEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.attachCursor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.getAppStateID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.createLobby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.detachCursor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.showLobby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.getSpaceID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.syncCursor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.destroyLobby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.getDefBattleApp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.getApp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.handleKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.IAppLoader.destroyBattle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.Collection3State - **INHERITS** -> holiday_ops.gui.impl.lobby.states.CollectionState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.Collection3State - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.Collection3State._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.BaseState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.BaseState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.BaseState.playTransitionSound (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.BaseState.switchCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.BaseState.serializeParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.BaseState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.BaseState._BaseState__setPendingGoTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.BaseState._BaseState__startIntroInHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.BaseState.compareParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.BaseState.goTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.BaseState.addNavigationTransition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.states.BaseState._app (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.BaseState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.states.BaseState._onEntered (Runtime class dictionary)