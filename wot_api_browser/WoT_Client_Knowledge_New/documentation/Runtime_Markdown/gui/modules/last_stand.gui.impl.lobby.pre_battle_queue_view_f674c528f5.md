# last_stand.gui.impl.lobby.pre_battle_queue_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.pre_battle_queue_view
- **Objects:** 177
- **Updated:** 2026-12-02 11:20:58

## Objects

### last_stand.gui.impl.lobby.pre_battle_queue_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/pre_battle_queue_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "BaseView", 
    "CURRENT_QUEUE_TYPE_KEY", 
    "CameraRelatedEvents", 
    "DEFAULT_DIFFICULTY_MODIFIER", 
    "DifficultyItemModel", 
    "DifficultyTooltipView", 
    "EVENT_BUS_SCOPE", 
    "IAppLoader", 
    "IDifficultyLevelController", 
    "IItemsCache", 
    "ILSDifficultyMissionsController", 
    "LastStandSquadEntity", 
    "MS_IN_SECOND", 
    "POP_UP_CRITERIA", 
    "PRE_QUEUE_ENTER", 
    "PRE_QUEUE_EXIT", 
    "PreBattleQueueView", 
    "PreBattleQueueViewModel", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "SFViewLoadParams", 
    "StateEnum", 
    "VIEW_ALIAS", 
    "VehicleInfoBlockModel", 
    "ViewFlags", 
    "ViewSettings", 
    "WindowLayer", 
    "_BACKGROUND_ALPHA", 
    "absolute_import", 
    "dependency", 
    "events", 
    "fillPrestigeEmblemModel", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getFormattedMissionsList", 
    "getVehiclePrestige", 
    "hasVehiclePrestige", 
    "playSound", 
    "sf_lobby", 
    "time", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onClose", 
    "_onEventDisabled", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "lsCtrl", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._onEventDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.CURRENT_QUEUE_TYPE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

currentQueueType

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.CameraRelatedEvents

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

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.pre_battle_queue_view.DEFAULT_DIFFICULTY_MODIFIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getCompletedMissions", 
    "getIsLocked", 
    "getIsNew", 
    "getLevel", 
    "getMissionCount", 
    "getModifier", 
    "getState", 
    "setCompletedMissions", 
    "setIsLocked", 
    "setIsNew", 
    "setLevel", 
    "setMissionCount", 
    "setModifier", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getCompletedMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getMissionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setCompletedMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setMissionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_DifficultyTooltipView__completedMissions", 
    "_DifficultyTooltipView__difficulty", 
    "_DifficultyTooltipView__isHangar", 
    "_DifficultyTooltipView__isLocked", 
    "_DifficultyTooltipView__state", 
    "_MAX_BONUSES_IN_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "lsMissionsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Crew and Skills, Entities and Components

### last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "addArenaIDToCache", 
    "getAggregatedMissionRewards", 
    "getCompletedMissionsIndexByDifficulty", 
    "getIndexes", 
    "getMission", 
    "getMissionByIndex", 
    "getMissionIDByIndex", 
    "getMissionsCount", 
    "isArenaIDInCache", 
    "isEnabled", 
    "isProgressCompleted", 
    "missionsSorted", 
    "onDifficultyMissionsStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.addArenaIDToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getAggregatedMissionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMissionByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMissionIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMissionsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.isArenaIDInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.missionsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_LastStandSquadEntity__createUnitLeaveMeta", 
    "_LastStandSquadEntity__difficultyLevelCtrl", 
    "_LastStandSquadEntity__getLeaveSquadBuilder", 
    "_LastStandSquadEntity__showBuilderDialog", 
    "_LastStandSquadEntity__showEventDisabledDialog", 
    "_LastStandSquadEntity__updateQueueTypeFromUnit", 
    "_LastStandSquadEntity__updateVehiclesWatcher", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_onInventoryVehiclesUpdated", 
    "_onLevelsInfoReady", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_setDifficultyLevel", 
    "_showUnitActionNames", 
    "_updateEntityType", 
    "currentQueueType", 
    "doAction", 
    "doBattleQueue", 
    "eventsCache", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "leave", 
    "loadHangar", 
    "lobbyContext", 
    "lsCtrl", 
    "lsVehicleCtrl", 
    "prbEntity", 
    "setReserve", 
    "showDialog", 
    "storage", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onInventoryVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onLevelsInfoReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onUnitMemberVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accoundDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._setDifficultyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._updateEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.currentQueueType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.setReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.MS_IN_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PRE_QUEUE_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_matchmaker_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PRE_QUEUE_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_matchmaker_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_PreBattleQueueView__app", 
    "_PreBattleQueueView__fillCommonInfo", 
    "_PreBattleQueueView__fillSelectedDifficulty", 
    "_PreBattleQueueView__fillSelectedVehicle", 
    "_PreBattleQueueView__getSelectedDifficultyLevel", 
    "_PreBattleQueueView__onDifficultyLevelChanged", 
    "_PreBattleQueueView__onEscape", 
    "_PreBattleQueueView__onExitBattleButtonClick", 
    "_PreBattleQueueView__onMoveSpace", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_difficultyLevelCtrl", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_itemsCache", 
    "_loadModel", 
    "_lsMissionsCtrl", 
    "_onLoading", 
    "createToolTipContent", 
    "onUnitFlagsChanged", 
    "viewModel"
  ], 
  "bases": [
    "last_stand.gui.impl.lobby.base_view.BaseView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__fillCommonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__fillSelectedDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__fillSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__getSelectedDifficultyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onDifficultyLevelChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onExitBattleButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onMoveSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (moveTypeArgs=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._loadModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getIsExitButtonAvailable", 
    "getSelectedDifficultyType", 
    "getSelectedVehicleType", 
    "getTimerStartTime", 
    "onEscape", 
    "onExitBattle", 
    "selectedDifficulty", 
    "selectedVehicle", 
    "setIsExitButtonAvailable", 
    "setTimerStartTime"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.selectable_view_model.SelectableViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getIsExitButtonAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getSelectedDifficultyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getSelectedVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getTimerStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.selectedDifficulty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.selectedVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.setIsExitButtonAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.setTimerStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.SFViewLoadParams"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.StateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.StateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.StateEnum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.VIEW_ALIAS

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "emblem", 
    "getEmblemType", 
    "getRoleKey", 
    "setRoleKey"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.vehicle_info_model.VehicleInfoModel"
  ]
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.emblem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.getEmblemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.getRoleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.setRoleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewFlags"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Resources and Configuration

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Resources and Configuration

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Resources and Configuration

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Resources and Configuration

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Resources and Configuration

### last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Resources and Configuration

### last_stand.gui.impl.lobby.pre_battle_queue_view.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.pre_battle_queue_view._BACKGROUND_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.fillPrestigeEmblemModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, level, vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.impl.lobby.pre_battle_queue_view.getFormattedMissionsList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionsIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Missions and Objectives

### last_stand.gui.impl.lobby.pre_battle_queue_view.getVehiclePrestige

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.impl.lobby.pre_battle_queue_view.hasVehiclePrestige

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.impl.lobby.pre_battle_queue_view.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.pre_battle_queue_view.sf_lobby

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

## Relationships

- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **INHERITS** -> last_stand.gui.impl.lobby.base_view.BaseView (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__fillCommonInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onEscape (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__getSelectedDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__fillSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onMoveSpace (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._loadModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onDifficultyLevelChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__fillSelectedVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__app (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueView._PreBattleQueueView__onExitBattleButtonClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewFlags - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ViewFlags.getViewType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view - **IMPORTS** -> time (Runtime module namespace reference)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onServerSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._createActionsHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.doBattleQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._goToHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.showDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.setReserve (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.getQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._onLevelsInfoReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.currentQueueType (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.loadHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._showUnitActionNames (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.leave (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.doAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._createScheduler (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._updateEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._setDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.LastStandSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.StateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.StateEnum - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.StateEnum._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getModifier (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setIsLocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getMissionCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getIsLocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setModifier (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setCompletedMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getIsNew (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setState (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setMissionCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.setIsNew (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.DifficultyItemModel.getCompletedMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.BaseView._onEventDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMissionIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.missionsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getIndexes (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.addArenaIDToCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMissionByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMission (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getMissionsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.isArenaIDInCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ILSDifficultyMissionsController.getAggregatedMissionRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel - **INHERITS** -> gui.impl.gen.view_models.views.selectable_view_model.SelectableViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getSelectedDifficultyType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.selectedVehicle (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getIsExitButtonAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.setIsExitButtonAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.setTimerStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getTimerStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.selectedDifficulty (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.PreBattleQueueViewModel.getSelectedVehicleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.pre_battle_queue_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- last_stand.gui.impl.lobby.pre_battle_queue_view.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel - **INHERITS** -> gui.impl.gen.view_models.common.vehicle_info_model.VehicleInfoModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.getEmblemType (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.emblem (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.setRoleKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.VehicleInfoBlockModel.getRoleKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.SFViewLoadParams - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.pre_battle_queue_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.changeSpace (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.createBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.attachCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getAppStateID (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.createLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.detachCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.showLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getSpaceID (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.syncCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.destroyLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.getApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.handleKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.pre_battle_queue_view.IAppLoader.destroyBattle (Runtime class dictionary)