# gui.prb_control.factories.LegacyFactory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.factories.LegacyFactory
- **Objects:** 129
- **Updated:** 2026-12-02 11:15:40

## Objects

### gui.prb_control.factories.LegacyFactory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/factories/LegacyFactory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BattleSessionEntity", 
    "BattleSessionEntryPoint", 
    "BattleSessionListEntryPoint", 
    "CTRL_ENTITY_TYPE", 
    "ControlFactory", 
    "FUNCTIONAL_FLAG", 
    "FunctionalState", 
    "LeaveLegacyCtx", 
    "LegacyFactory", 
    "LegacyInitEntity", 
    "LegacyIntroEntity", 
    "LegacyIntroEntryPoint", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PlayerDecorator", 
    "TrainingEntity", 
    "TrainingEntryPoint", 
    "TrainingIntroEntity", 
    "TrainingIntroEntryPoint", 
    "_SUPPORTED_INTRO_BY_TYPE", 
    "collectLegacyEntity", 
    "collectLegacyEntryPoint", 
    "collectLegacyEntryPointByType", 
    "extendSupportedIntroByType", 
    "prb_getters", 
    "registerLegacyEntity", 
    "registerLegacyEntryPoint", 
    "registerLegacyEntryPointByType"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_goToHangar", 
    "_setPlayerReady", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getQueueType", 
    "getRoles", 
    "getRosters", 
    "getTeamLimits", 
    "init", 
    "isGUIProcessed", 
    "prb_onPlayerRosterChanged", 
    "prb_onPlayerStateChanged", 
    "prb_onRosterReceived", 
    "prb_onSettingUpdated", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity._setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getRoles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getRosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getTeamLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.isGUIProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, prevRoster, roster, actorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onRosterReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "join", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "create", 
    "isVisualOnly", 
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.isVisualOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.factories.LegacyFactory.CTRL_ENTITY_TYPE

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

### gui.prb_control.factories.LegacyFactory.ControlFactory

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

### gui.prb_control.factories.LegacyFactory.ControlFactory._createEntityByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entityType, available, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.ControlFactory._createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.ControlFactory._createEntryByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entryType, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.ControlFactory.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.ControlFactory.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.ControlFactory.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.ControlFactory.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.ControlFactory.createPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.ControlFactory.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.FUNCTIONAL_FLAG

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

### gui.prb_control.factories.LegacyFactory.FunctionalState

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

### gui.prb_control.factories.LegacyFactory.FunctionalState._FunctionalState__getQueueTypeByPrbType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.LegacyFactory.FunctionalState.doLeaveToAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.factories.LegacyFactory.FunctionalState.isInLegacy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.FunctionalState.isInPreQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.LegacyFactory.FunctionalState.isInSpecialPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.factories.LegacyFactory.FunctionalState.isInUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.FunctionalState.isNavigationDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.FunctionalState.isQueueSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.LegacyFactory.FunctionalState.isReadyActionSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.factories.LegacyFactory.LegacyFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LegacyFactory__createByAccountState", 
    "_LegacyFactory__createByFlags", 
    "_LegacyFactory__createByPrbType", 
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

### gui.prb_control.factories.LegacyFactory.LegacyFactory._LegacyFactory__createByAccountState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LegacyFactory._LegacyFactory__createByFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LegacyFactory._LegacyFactory__createByPrbType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LegacyFactory.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.LegacyFactory.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LegacyFactory.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LegacyFactory.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LegacyFactory.createPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LegacyFactory.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.LegacyInitEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LegacyInitEntity__isPrebattleInited", 
    "fini", 
    "init", 
    "prb_onRosterReceived", 
    "prb_onSettingsReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.LegacyInitEntity._LegacyInitEntity__isPrebattleInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyInitEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.LegacyInitEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyInitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.LegacyInitEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyInitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.LegacyInitEntity.prb_onRosterReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyInitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.LegacyFactory.LegacyInitEntity.prb_onSettingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyInitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Resources and Configuration

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_onListReceived", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "init", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity._onListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Missions and Objectives

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.PREBATTLE_ACTION_NAME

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

### gui.prb_control.factories.LegacyFactory.PREBATTLE_TYPE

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

### gui.prb_control.factories.LegacyFactory.PlayerDecorator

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

### gui.prb_control.factories.LegacyFactory.TrainingEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_TrainingEntity__enterTrainingRoom", 
    "_TrainingEntity__onPlayerReady", 
    "_TrainingEntity__onSettingChanged", 
    "_TrainingEntity__updateTrainingLimits", 
    "_TrainingEntity__updateVehiclesWatcher", 
    "_TrainingEntity__validateStatus", 
    "_createActionsValidator", 
    "_setPlayerReady", 
    "_validateStatusIfModeChanged", 
    "assign", 
    "canPlayerDoAction", 
    "changeArenaGui", 
    "changeArenaVoip", 
    "changeSettings", 
    "changeUserObserverStatus", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getRosters", 
    "getTeamLimits", 
    "hasGUIPage", 
    "init", 
    "prb_onPlayerStateChanged", 
    "prb_onPropertyUpdated", 
    "resetPlayerState", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__enterTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__onPlayerReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__onSettingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__updateTrainingLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__updateVehiclesWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__validateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity._setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity._validateStatusIfModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.changeArenaGui

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.LegacyFactory.TrainingEntity.changeArenaVoip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.LegacyFactory.TrainingEntity.changeSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.changeUserObserverStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### gui.prb_control.factories.LegacyFactory.TrainingEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.getRosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.getTeamLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.hasGUIPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.prb_onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.prb_onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, propertyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canCreate", 
    "create"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntryPoint.canCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntryPoint"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntryPoint"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_createActionsValidator", 
    "_goToHangar", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.factories.LegacyFactory.collectLegacyEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.collectLegacyEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.collectLegacyEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.extendSupportedIntroByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.registerLegacyEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entityCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.LegacyFactory.registerLegacyEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionName, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.factories.LegacyFactory.registerLegacyEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.factories.LegacyFactory.PlayerDecorator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.TrainingEntryPoint - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.TrainingEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntryPoint.create (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntryPoint.canCreate (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.FunctionalState.isNavigationDisabled (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.FunctionalState.doLeaveToAcceptInvite (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.FunctionalState.isInLegacy (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.FunctionalState.isInSpecialPrebattle (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.FunctionalState.isQueueSelected (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.FunctionalState.isInUnit (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.FunctionalState.isReadyActionSupported (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.FunctionalState.isInPreQueue (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.FunctionalState._FunctionalState__getQueueTypeByPrbType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__onSettingChanged (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.changeArenaGui (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.changeSettings (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.getTeamLimits (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__onPlayerReady (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.changeArenaVoip (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__validateStatus (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.hasGUIPage (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.changeUserObserverStatus (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.doAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity._validateStatusIfModeChanged (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__updateVehiclesWatcher (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.init (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.showGUI (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity._setPlayerReady (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__updateTrainingLimits (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__enterTrainingRoom (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.assign (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingEntity.getRosters (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getRoles (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onSettingUpdated (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getTeamLimits (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.isGUIProcessed (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.doAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.init (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.showGUI (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onRosterReceived (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity._setPlayerReady (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getRosters (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.join (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.select (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.create (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint.join (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint.create (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntryPoint - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.factories.LegacyFactory.LegacyFactory - **INHERITS** -> gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyFactory._LegacyFactory__createByFlags (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyFactory._LegacyFactory__createByPrbType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyFactory._LegacyFactory__createByAccountState (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx.getID (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyInitEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.LegacyInitEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyInitEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyInitEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyInitEntity._LegacyInitEntity__isPrebattleInited (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyInitEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyInitEntity.prb_onRosterReceived (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyInitEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyInitEntity.prb_onSettingsReceived (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyInitEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyInitEntity.init (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.ControlFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.ControlFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.ControlFactory._createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.ControlFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.ControlFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.ControlFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.ControlFactory._createEntryByType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.ControlFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.ControlFactory._createEntityByType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.ControlFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingIntroEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.doAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.init (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.TrainingIntroEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.join (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.isVisualOnly (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.create (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyIntroEntity._onListReceived (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity - **DECLARES_METHOD** -> gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.init (Runtime class dictionary)