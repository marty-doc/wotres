# battle_royale.gui.prb_control.entities.regular.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.prb_control.entities.regular.pre_queue.entity
- **Objects:** 133
- **Updated:** 2026-12-02 10:57:47

## Objects

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BRQueueCtx", 
    "BattleRoyaleActionsValidator", 
    "BattleRoyaleEntity", 
    "BattleRoyaleEntryPoint", 
    "BattleRoyalePermissions", 
    "BattleRoyaleSubMode", 
    "BattleRoyaleVehiclesWatcher", 
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "IBattleRoyaleController", 
    "JoinBRPreQueueModeCtx", 
    "JoinPreQueueModeCtx", 
    "PREBATTLE_ACTION_NAME", 
    "PRE_QUEUE_JOIN_ERRORS", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "RoyaleScheduler", 
    "SUB_MODE_ID_KEY", 
    "SelectResult", 
    "SpecialModeQueueCtx", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "isBattleResultsStateEntered", 
    "logging", 
    "prequeue_storage_getter", 
    "typing"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BRQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getCurrentSubModeID"
  ], 
  "bases": [
    "gui.prb_control.entities.special_mode.pre_queue.ctx.SpecialModeQueueCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BRQueueCtx.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BRQueueCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createStateValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleRoyaleEntity__battleRoyaleController", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToHangar", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init", 
    "resetPlayerState"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattleRoyaleEntryPoint__battleRoyaleController", 
    "_getFilterStates", 
    "makeDefCtx", 
    "select", 
    "setExtData"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint._getFilterStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint.setExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyalePermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattleRoyalePermissions__battleRoyaleController", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyalePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyalePermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleSubMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_RANGE", 
    "SOLO_DYNAMIC_MODE_ID", 
    "SOLO_MODE_ID", 
    "SQUAD_MODE_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.FUNCTIONAL_FLAG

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Entities and Components, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Statistics and Analytics, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, BigWorld Engine, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Ballistics and Shells, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinBRPreQueueModeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_JoinBRPreQueueModeCtx__selectedSubModeID", 
    "getSelectedSubModeID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinBRPreQueueModeCtx.getSelectedSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinBRPreQueueModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinPreQueueModeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinPreQueueModeCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinPreQueueModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PREBATTLE_ACTION_NAME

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "NOT_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.QUEUE_TYPE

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RoyaleScheduler__battleRoyaleController", 
    "_RoyaleScheduler__update", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler._RoyaleScheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SUB_MODE_ID_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

SubModeId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(isProcessed, newEntry)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SpecialModeQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SpecialModeQueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SpecialModeQueueCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity._logger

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.g_currentVehicle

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.g_eventDispatcher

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.isBattleResultsStateEntered

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.prequeue_storage_getter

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.prb_control.entities.regular.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinPreQueueModeCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinPreQueueModeCtx - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinPreQueueModeCtx.getID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyalePermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyalePermissions - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyalePermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BRQueueCtx - **INHERITS** -> gui.prb_control.entities.special_mode.pre_queue.ctx.SpecialModeQueueCtx (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BRQueueCtx - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BRQueueCtx.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleVehiclesWatcher - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinBRPreQueueModeCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinBRPreQueueModeCtx - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinBRPreQueueModeCtx.getSelectedSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SpecialModeQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SpecialModeQueueCtx - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SpecialModeQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleSubMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._goToQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._createActionsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.getPermissions (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.doSelectAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._doQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._doDequeue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.resetPlayerState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._exitFromQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._makeQueueCtxByAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._goToHangar (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._createScheduler (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler._RoyaleScheduler__update (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint.setExtData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint.makeDefCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint.select (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint._getFilterStates (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleActionsValidator._createStateValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)