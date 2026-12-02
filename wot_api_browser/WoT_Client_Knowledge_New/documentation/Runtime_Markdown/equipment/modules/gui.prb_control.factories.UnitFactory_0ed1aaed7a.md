# gui.prb_control.factories.UnitFactory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.factories.UnitFactory
- **Objects:** 262
- **Updated:** 2026-12-02 11:15:41

## Objects

### gui.prb_control.factories.UnitFactory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/factories/UnitFactory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "CTRL_ENTITY_TYPE", 
    "ControlFactory", 
    "ESportIntroEntity", 
    "ESportIntroEntry", 
    "EventBattleSquadEntity", 
    "EventBattleSquadEntryPoint", 
    "FUNCTIONAL_FLAG", 
    "FunctionalState", 
    "LOG_ERROR", 
    "LeaveUnitCtx", 
    "MapboxSquadEntity", 
    "MapboxSquadEntryPoint", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PlayerDecorator", 
    "PublicBrowserEntity", 
    "PublicBrowserEntryPoint", 
    "PublicEntity", 
    "PublicEntryPoint", 
    "RandomSquadEntity", 
    "RandomSquadEntryPoint", 
    "StrongholdBrowserEntity", 
    "StrongholdBrowserEntryPoint", 
    "StrongholdEntity", 
    "StrongholdEntryPoint", 
    "UnitFactory", 
    "UnitIntroEntity", 
    "_SUPPORTED_BROWSER_BY_TYPE", 
    "_SUPPORTED_INTRO_BY_TYPE", 
    "collectUnitEntity", 
    "collectUnitEntryPoint", 
    "collectUnitEntryPointByType", 
    "prb_getters", 
    "registerUnitEntity", 
    "registerUnitEntryPoint", 
    "registerUnitEntryPointByType"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.CTRL_ENTITY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ControlFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_createEntityByType", 
    "_createEntryByAction", 
    "_createEntryByType", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createPlayerInfo", 
    "createStateEntity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.ControlFactory._createEntityByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entityType, available, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ControlFactory._createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.ControlFactory._createEntryByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entryType, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.ControlFactory.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ControlFactory.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.ControlFactory.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.ControlFactory.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.ControlFactory.createPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.ControlFactory.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_loadUnit", 
    "_showWindow", 
    "_unloadUnit", 
    "acceptSearch", 
    "declineSearch", 
    "doAutoSearch", 
    "doSelectAction", 
    "fini", 
    "getSelectedVehicles", 
    "hasLockedState", 
    "init", 
    "initEvents", 
    "resetPlayerState", 
    "setSelectedVehicles"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitIntroEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity._loadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity._showWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.ESportIntroEntity._unloadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.acceptSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.declineSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.doAutoSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.getSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.initEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.setSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.factories.UnitFactory.ESportIntroEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitIntroEntryPoint"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_EventBattleSquadEntity__eventBattlesCtrl", 
    "_EventBattleSquadEntity__showDialog", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_showUnitActionNames", 
    "fini", 
    "getConfirmDialogMeta", 
    "getLeaderEventEnqueueData", 
    "getQueueType", 
    "init", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._EventBattleSquadEntity__showDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

**Additional Topics:** Events and Handlers, Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.getLeaderEventEnqueueData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_doCreate", 
    "makeDefCtx", 
    "setKeepCurrentView"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint.setKeepCurrentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keepCurrentView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Events and Handlers

### gui.prb_control.factories.UnitFactory.FUNCTIONAL_FLAG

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

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.FunctionalState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_FunctionalState__getQueueTypeByPrbType", 
    "ctrlTypeID", 
    "doLeaveToAcceptInvite", 
    "entityTypeID", 
    "funcFlags", 
    "funcState", 
    "hasLockedState", 
    "hasModalEntity", 
    "isInLegacy", 
    "isInPreQueue", 
    "isInSpecialPrebattle", 
    "isInUnit", 
    "isIntroMode", 
    "isNavigationDisabled", 
    "isQueueSelected", 
    "isReadyActionSupported", 
    "rosterType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.FunctionalState._FunctionalState__getQueueTypeByPrbType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.UnitFactory.FunctionalState.doLeaveToAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.factories.UnitFactory.FunctionalState.isInLegacy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.FunctionalState.isInPreQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.UnitFactory.FunctionalState.isInSpecialPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.factories.UnitFactory.FunctionalState.isInUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.FunctionalState.isNavigationDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.FunctionalState.isQueueSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.UnitFactory.FunctionalState.isReadyActionSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.LeaveUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getCooldown", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.LeaveUnitCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.LeaveUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.LeaveUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.LeaveUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_MapboxSquadEntity__eventsCache", 
    "_MapboxSquadEntity__lobbyContext", 
    "_MapboxSquadEntity__mapboxCtrl", 
    "_MapboxSquadEntity__onVehicleClientStateChanged", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_createScheduler", 
    "_onInventoryVehiclesUpdated", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_showUnitActionNames", 
    "_vehicleStateCondition", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "getSquadLevelBounds", 
    "init", 
    "isBalancedSquadEnabled", 
    "leave", 
    "squadRestrictions", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity", 
    "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._MapboxSquadEntity__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._onInventoryVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._onUnitMemberVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_doCreate", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.factories.UnitFactory.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.factories.UnitFactory.PlayerDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isCreator", 
    "isReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.prb_control.factories.UnitFactory.PublicBrowserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "doSelectAction", 
    "fini", 
    "getBrowser", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.PublicBrowserEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.PublicBrowserEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.PublicBrowserEntity.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.PublicBrowserEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.PublicBrowserEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntryPoint"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.PublicEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_createActionsValidator", 
    "_createRosterSettings", 
    "doSelectAction", 
    "getQueueType", 
    "unit_onUnitPlayerRoleChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.PublicEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.PublicEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.UnitFactory.PublicEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.PublicEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.UnitFactory.PublicEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.PublicEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportEntryPoint"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_onInventoryVehiclesUpdated", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_vehicleStateCondition", 
    "doAction", 
    "doBattleQueue", 
    "doSelectAction", 
    "eventsCache", 
    "fini", 
    "getQueueType", 
    "getSquadLevelBounds", 
    "init", 
    "isBalancedSquadEnabled", 
    "lobbyContext", 
    "squadRestrictions", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity", 
    "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._onInventoryVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._onUnitMemberVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.factories.UnitFactory.RandomSquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_doCreate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.RandomSquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntryPoint"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_loadUnit", 
    "_unloadUnit", 
    "canKeepMode", 
    "fini", 
    "getPermissions", 
    "init", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity._loadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity._unloadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 109, 
  "attribute_names": [
    "MATCHMAKING_BATTLE_BUTTON_BATTLE", 
    "MATCHMAKING_BATTLE_BUTTON_SORTIE", 
    "MATCHMAKING_ZERO_TIME_WAITING_FOR_DATA", 
    "SH_REQUEST_COOLDOWN", 
    "_StrongholdEntity__calculatePeripheryTimeHelper", 
    "_StrongholdEntity__cancelMatchmakingTimer", 
    "_StrongholdEntity__checkBattleMode", 
    "_StrongholdEntity__checkStrongholdEvent", 
    "_StrongholdEntity__doClockworkLogic", 
    "_StrongholdEntity__frozenVehiclesReceived", 
    "_StrongholdEntity__frozenVehiclesUpdated", 
    "_StrongholdEntity__gameSession", 
    "_StrongholdEntity__getEventFrozenVehicles", 
    "_StrongholdEntity__isAnyPlayerEquipmentCommander", 
    "_StrongholdEntity__isEquipmentRoleChanged", 
    "_StrongholdEntity__isMatchmakingTimerLoopExist", 
    "_StrongholdEntity__isStrongholdEventEnabled", 
    "_StrongholdEntity__onCommanderChanged", 
    "_StrongholdEntity__onExternalLegionariesMatchingToggle", 
    "_StrongholdEntity__onParentControlNotify", 
    "_StrongholdEntity__onReadyButtonEnabled", 
    "_StrongholdEntity__onStrongholdUpdate", 
    "_StrongholdEntity__onUnfreezeVehicleDialogCallback", 
    "_StrongholdEntity__onUpdateHeader", 
    "_StrongholdEntity__onUpdateReserve", 
    "_StrongholdEntity__onUpdateState", 
    "_StrongholdEntity__onUpdateTimer", 
    "_StrongholdEntity__processResponseMessage", 
    "_StrongholdEntity__unfreezeVehicleRequestCallback", 
    "_StrongholdEntity__updateRosterSettings", 
    "_buildPermissions", 
    "_buildPlayerInfo", 
    "_buildStats", 
    "_convertUTCStructToLocalTimestamp", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_getClanMembers", 
    "_getCurrentUTCTime", 
    "_getRequestHandlers", 
    "_getRequestProcessor", 
    "_getUnitRevision", 
    "_hasInArenaMembers", 
    "_isInQueue", 
    "_isPlayerInSlot", 
    "_onPlayersMatchingDataUpdated", 
    "_showUnitActionNames", 
    "_updateMatchmakingTimer", 
    "animationNotAvailable", 
    "assign", 
    "canKeepMode", 
    "canPlayerDoAction", 
    "canShowMaintenance", 
    "canShowStrongholdsBattleQueue", 
    "changeOpened", 
    "doBattleQueue", 
    "doSelectAction", 
    "exitFromPlayersMatchingMode", 
    "fini", 
    "forceTimerEvent", 
    "getCandidates", 
    "getConfirmDialogMeta", 
    "getEventFrozenVehicles", 
    "getIsStrongholdEventEnabled", 
    "getMatchmakingInfo", 
    "getQueueType", 
    "getRosterSettings", 
    "getSecondsCountInPlayersMatching", 
    "getSlotFilters", 
    "getSlotsInPlayersMatching", 
    "getStrongholdSettings", 
    "hasEventFrozenVehicles", 
    "hasLockedState", 
    "inPlayersMatchingMode", 
    "init", 
    "initEvents", 
    "isFirstBattle", 
    "isPlayerJoined", 
    "isPlayersMatchingAvailable", 
    "isSortie", 
    "isStrongholdSettingsValid", 
    "isStrongholdUnitFreezed", 
    "isStrongholdUnitWaitingForData", 
    "leave", 
    "onUnfreezeVehicleInSlot", 
    "onUnitErrorReceived", 
    "onUnitNotifyReceived", 
    "onUnitResponseReceived", 
    "rejoin", 
    "request", 
    "requestMaintenanceUpdate", 
    "requestSlotVehicleFilters", 
    "requestUpdateStronghold", 
    "setEquipmentCommander", 
    "setReserve", 
    "setVehicleTypeFilter", 
    "setVehiclesFilter", 
    "stopPlayersMatching", 
    "strongholdDataChanged", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitFlagsChanged", 
    "unit_onUnitMembersListChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unsetReserve", 
    "updateStrongholdData"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.SH_REQUEST_COOLDOWN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__calculatePeripheryTimeHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseTimeUTC)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__cancelMatchmakingTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__checkBattleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, isFirstBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__checkStrongholdEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Events and Handlers

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__doClockworkLogic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__frozenVehiclesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__frozenVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updatedSpaIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__getEventFrozenVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Events and Handlers

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isAnyPlayerEquipmentCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isEquipmentRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (left, right)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isMatchmakingTimerLoopExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isStrongholdEventEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Events and Handlers

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onCommanderChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onExternalLegionariesMatchingToggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inExternalLegionariesMatching)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onParentControlNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Events and Handlers

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onReadyButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onStrongholdUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUnfreezeVehicleDialogCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, playerSpaID, vehicleCD, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__processResponseMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__unfreezeVehicleRequestCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response, playerSpaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** Client-Server Communication, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__updateRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._buildPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._buildStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgrID, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._convertUTCStructToLocalTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Events and Handlers

### gui.prb_control.factories.UnitFactory.StrongholdEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._getClanMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** Clans and Team Play

### gui.prb_control.factories.UnitFactory.StrongholdEntity._getCurrentUTCTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._getRequestHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity._getRequestProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity._getUnitRevision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._hasInArenaMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity._isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._isPlayerInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._onPlayersMatchingDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity._updateMatchmakingTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.animationNotAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** Animation, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.canShowMaintenance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.canShowStrongholdsBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.changeOpened

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.exitFromPlayersMatchingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.forceTimerEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Events and Handlers

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getCandidates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getEventFrozenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Events and Handlers

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getIsStrongholdEventEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Events and Handlers

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getMatchmakingInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getSecondsCountInPlayersMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getSlotFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getSlotsInPlayersMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getStrongholdSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.hasEventFrozenVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Events and Handlers

### gui.prb_control.factories.UnitFactory.StrongholdEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.inPlayersMatchingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.initEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Events and Handlers

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isFirstBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isPlayersMatchingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isSortie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isStrongholdSettingsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isStrongholdUnitFreezed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isStrongholdUnitWaitingForData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnfreezeVehicleInSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnitErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, unitMgrID, errorCode, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnitNotifyReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgrID, notifyCode, notifyString, argsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Events and Handlers

### gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnitResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.requestMaintenanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.requestSlotVehicleFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.requestUpdateStronghold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.setEquipmentCommander

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### gui.prb_control.factories.UnitFactory.StrongholdEntity.setReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.setVehicleTypeFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.setVehiclesFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.stopPlayersMatching

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.strongholdDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevFlags, nextFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.unsetReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntity.updateStrongholdData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_StrongholdEntryPoint__cancelProcessingTimeout", 
    "_StrongholdEntryPoint__clear", 
    "_StrongholdEntryPoint__ctxProcessingTimeout", 
    "_StrongholdEntryPoint__startProcessingCtx", 
    "create", 
    "join", 
    "onUnitJoined"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__cancelProcessingTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint"
}

**Additional Topics:** Clans and Team Play, User Interface, Platform and System Integration, Timers and Scheduling

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__ctxProcessingTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint"
}

**Additional Topics:** Clans and Team Play, User Interface, Platform and System Integration, Timers and Scheduling

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__startProcessingCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint"
}

**Additional Topics:** Clans and Team Play, User Interface, Platform and System Integration

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint.onUnitJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgrID, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.factories.UnitFactory.UnitFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_UnitFactory__createByAccountState", 
    "_UnitFactory__createByFlags", 
    "_UnitFactory__createByPrbType", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createPlayerInfo", 
    "createStateEntity"
  ], 
  "bases": [
    "gui.prb_control.factories.ControlFactory.ControlFactory"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.UnitFactory._UnitFactory__createByAccountState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.UnitFactory._UnitFactory__createByFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.UnitFactory._UnitFactory__createByPrbType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.UnitFactory.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.UnitFactory.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.UnitFactory.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.UnitFactory.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.UnitFactory.createPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.UnitFactory.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.UnitIntroEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.collectUnitEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.collectUnitEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.collectUnitEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.registerUnitEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entityCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.UnitFactory.registerUnitEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionName, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.factories.UnitFactory.registerUnitEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitBrowserEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory - **INHERITS** -> gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.UnitFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.UnitFactory._UnitFactory__createByPrbType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.UnitFactory._UnitFactory__createByAccountState (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.UnitFactory._UnitFactory__createByFlags (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.UnitFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.UnitFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.UnitFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.UnitFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.UnitFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PlayerDecorator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.ESportIntroEntry - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__cancelProcessingTimeout (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntryPoint.join (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__ctxProcessingTimeout (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntryPoint.create (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__clear (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__startProcessingCtx (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntryPoint.onUnitJoined (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.RandomSquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.requestSlotVehicleFilters (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.isFirstBattle (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isMatchmakingTimerLoopExist (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.isStrongholdSettingsValid (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isAnyPlayerEquipmentCommander (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__checkBattleMode (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__unfreezeVehicleRequestCallback (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._hasInArenaMembers (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.requestMaintenanceUpdate (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.setVehiclesFilter (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__calculatePeripheryTimeHelper (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__frozenVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.changeOpened (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.isStrongholdUnitFreezed (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__getEventFrozenVehicles (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isStrongholdEventEnabled (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.setVehicleTypeFilter (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnfreezeVehicleInSlot (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._convertUTCStructToLocalTimestamp (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._getCurrentUTCTime (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.rejoin (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.getIsStrongholdEventEnabled (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isEquipmentRoleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.getSecondsCountInPlayersMatching (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateHeader (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.setReserve (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.getStrongholdSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onExternalLegionariesMatchingToggle (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._getUnitRevision (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__cancelMatchmakingTimer (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._getRequestHandlers (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.exitFromPlayersMatchingMode (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.hasEventFrozenVehicles (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUnfreezeVehicleDialogCallback (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onParentControlNotify (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._updateMatchmakingTimer (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateReserve (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_PROPERTY** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.isPlayersMatchingAvailable (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__frozenVehiclesReceived (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.stopPlayersMatching (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.getRosterSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._getRequestProcessor (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__processResponseMessage (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnitResponseReceived (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.isStrongholdUnitWaitingForData (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.animationNotAvailable (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__checkStrongholdEvent (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._onPlayersMatchingDataUpdated (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._buildPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.getEventFrozenVehicles (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.unsetReserve (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.strongholdDataChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.inPlayersMatchingMode (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._isInQueue (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onCommanderChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.SH_REQUEST_COOLDOWN (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.getCandidates (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.canShowStrongholdsBattleQueue (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.isSortie (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.requestUpdateStronghold (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__doClockworkLogic (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__updateRosterSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateTimer (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onReadyButtonEnabled (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateState (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._isPlayerInSlot (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._buildStats (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.setEquipmentCommander (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnitNotifyReceived (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.canShowMaintenance (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.getSlotsInPlayersMatching (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.initEvents (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.request (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.forceTimerEvent (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.updateStrongholdData (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onStrongholdUpdate (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.getMatchmakingInfo (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity._getClanMembers (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.getSlotFilters (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.assign (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.StrongholdEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint.setKeepCurrentView (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicEntity - **INHERITS** -> gui.prb_control.entities.e_sport.unit.entity.ESportEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.PublicEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.PublicEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.PublicEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.PublicEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.PublicEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.PublicEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.UnitIntroEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.PublicBrowserEntity - **INHERITS** -> gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.PublicBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.PublicBrowserEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.PublicBrowserEntity.getBrowser (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.PublicBrowserEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.PublicBrowserEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_PROPERTY** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity.squadRestrictions (Runtime property descriptor)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity._onServerSettingChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_PROPERTY** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity._MapboxSquadEntity__onVehicleClientStateChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.factories.UnitFactory.FunctionalState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.FunctionalState.isNavigationDisabled (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.FunctionalState.doLeaveToAcceptInvite (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.FunctionalState.isInLegacy (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.FunctionalState.isInSpecialPrebattle (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.FunctionalState.isQueueSelected (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.FunctionalState.isInUnit (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.FunctionalState.isReadyActionSupported (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.FunctionalState.isInPreQueue (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.FunctionalState._FunctionalState__getQueueTypeByPrbType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity.declineSearch (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity.doAutoSearch (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity._showWindow (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity.getSelectedVehicles (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity.initEvents (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity.acceptSearch (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity.setSelectedVehicles (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ESportIntroEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.PublicEntryPoint - **INHERITS** -> gui.prb_control.entities.e_sport.unit.entity.ESportEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.ControlFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ControlFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ControlFactory._createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ControlFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ControlFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ControlFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ControlFactory._createEntryByType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ControlFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ControlFactory._createEntityByType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.ControlFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **DECLARES_PROPERTY** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._EventBattleSquadEntity__showDialog (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.getLeaderEventEnqueueData (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.LeaveUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.LeaveUnitCtx - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.LeaveUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.LeaveUnitCtx - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.LeaveUnitCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_PROPERTY** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.squadRestrictions (Runtime property descriptor)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity._onServerSettingChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.doAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicBrowserEntryPoint - **INHERITS** -> gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntryPoint (Runtime class __bases__)