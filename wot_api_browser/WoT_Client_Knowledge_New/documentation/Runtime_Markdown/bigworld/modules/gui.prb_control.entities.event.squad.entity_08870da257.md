# gui.prb_control.entities.event.squad.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/gui.prb_control.entities.event.squad.entity
- **Objects:** 83
- **Updated:** 2026-12-02 11:15:23

## Objects

### gui.prb_control.entities.event.squad.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/event/squad/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BigWorld", 
    "DialogsInterface", 
    "EventBattleSquadActionsHandler", 
    "EventBattleSquadActionsValidator", 
    "EventBattleSquadEntity", 
    "EventBattleSquadEntryPoint", 
    "EventSquadScheduler", 
    "EventSquadSettingsCtx", 
    "FUNCTIONAL_FLAG", 
    "IEventBattlesController", 
    "LOG_DEBUG", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "ReprInjector", 
    "SetReadyUnitCtx", 
    "SetVehicleUnitCtx", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadSettingsCtx", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "getPlayerDatabaseID", 
    "prb_settings", 
    "prequeue_storage_getter", 
    "rally_dialog_meta", 
    "vehicleAmmoCheck"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._EventBattleSquadEntity__showDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

**Additional Topics:** Events and Handlers, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.getLeaderEventEnqueueData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint.setKeepCurrentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keepCurrentView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.prb_control.entities.event.squad.entity.EventSquadScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_doLeave", 
    "_doSelect", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.EventSquadScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventSquadScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.EventSquadScheduler._doSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventSquadScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.EventSquadScheduler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventSquadScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.EventSquadSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_keepCurrentView", 
    "getKeepCurrentView"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.EventSquadSettingsCtx.getKeepCurrentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventSquadSettingsCtx"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.event.squad.entity.FUNCTIONAL_FLAG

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.IEventBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getConfig", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onPrimeTimeStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.IEventBattlesController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.IEventBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.IEventBattlesController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.IEventBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.IEventBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.IEventBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.IEventBattlesController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.IEventBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.prb_control.entities.event.squad.entity.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.event.squad.entity.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.event.squad.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.ReprInjector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.ReprInjector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SetReadyUnitCtx__isReady", 
    "getRequestType", 
    "isReady", 
    "resetVehicle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SetVehicleUnitCtx__vehInvID", 
    "_SetVehicleUnitCtx__vehTypeCD", 
    "getRequestType", 
    "getVehInvID", 
    "getVehTypeCD", 
    "setReady"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx.getVehInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx.getVehTypeCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_SquadEntity__appLoader", 
    "_SquadEntity__clearCustomVehicleStates", 
    "_SquadEntity__resourceSplitter", 
    "_SquadEntity__showDefaultDialog", 
    "_buildPermissions", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_showUnitActionNames", 
    "_updateVehicleState", 
    "_vehicleStateCondition", 
    "canKeepMode", 
    "doSelectAction", 
    "fini", 
    "getSquadLevelBounds", 
    "hasLockedState", 
    "init", 
    "invalidateVehicleStates", 
    "isBalancedSquadEnabled", 
    "loadHangar", 
    "rejoin", 
    "setVehicle", 
    "showDialog", 
    "unit_onUnitRosterChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.event.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.event.squad.entity.SquadEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity._updateVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.event.squad.entity.SquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity.invalidateVehicleStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.event.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SquadSettingsCtx__accountsToInvite", 
    "getAccountsToInvite", 
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadSettingsCtx.getAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadSettingsCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.SquadSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.event.squad.entity.g_currentVehicle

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.prequeue_storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.entity.vehicleAmmoCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.event.squad.entity - **IMPORTS** -> gui.Scaleform.daapi.view.dialogs.rally_dialog_meta (Runtime module namespace reference)
- gui.prb_control.entities.event.squad.entity - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.event.squad.entity.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.IEventBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.IEventBattlesController.getConfig (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.IEventBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.IEventBattlesController.isAvailable (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.IEventBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.IEventBattlesController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.IEventBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.IEventBattlesController.isFrozen (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_PROPERTY** -> gui.prb_control.entities.event.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.init (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventSquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.EventSquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventSquadSettingsCtx.getKeepCurrentView (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint.setKeepCurrentView (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx.isReady (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventSquadScheduler - **INHERITS** -> gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.EventSquadScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventSquadScheduler._doSelect (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventSquadScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventSquadScheduler._doLeave (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventSquadScheduler - **DECLARES_PROPERTY** -> gui.prb_control.entities.event.squad.entity.EventSquadScheduler.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.event.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx.getVehInvID (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx.getVehTypeCD (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **DECLARES_PROPERTY** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.init (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._EventBattleSquadEntity__showDialog (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.getLeaderEventEnqueueData (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.event.squad.entity - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.prb_control.entities.event.squad.entity.SquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadSettingsCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.entity.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.event.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)