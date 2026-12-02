# battle_royale.gui.prb_control.entities.regular.squad.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.prb_control.entities.regular.squad.entity
- **Objects:** 104
- **Updated:** 2026-12-02 10:57:47

## Objects

### battle_royale.gui.prb_control.entities.regular.squad.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BattleRoyalePlatoonEvent", 
    "BattleRoyaleSquadActionsHandler", 
    "BattleRoyaleSquadActionsValidator", 
    "BattleRoyaleSquadEntity", 
    "BattleRoyaleSquadEntryPoint", 
    "BattleRoyaleSubMode", 
    "BattleRoyaleVehiclesWatcher", 
    "EVENT_BUS_SCOPE", 
    "FUNCTIONAL_FLAG", 
    "IBattleRoyaleController", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "RoyaleScheduler", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadSettingsCtx", 
    "UNIT_RESTRICTION", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "g_eventDispatcher", 
    "isBattleResultsStateEntered", 
    "prequeue_storage_getter"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyalePlatoonEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "LEAVED_PLATOON"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadActionsHandler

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadActionsValidator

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BattleRoyaleSquadEntity__battleRoyaleController", 
    "_VALID_RESTRICTIONS", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_showUnitActionNames", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "isVehiclesReadyToBattle", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity.isVehiclesReadyToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntryPoint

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSubMode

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

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleVehiclesWatcher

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

### battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.EVENT_BUS_SCOPE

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.prb_control.entities.regular.squad.entity.FUNCTIONAL_FLAG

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

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController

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

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Entities and Components, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Statistics and Analytics, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, BigWorld Engine, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Ballistics and Shells, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.PREBATTLE_ACTION_NAME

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

### battle_royale.gui.prb_control.entities.regular.squad.entity.PREBATTLE_TYPE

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.QUEUE_TYPE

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

### battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler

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

### battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler._RoyaleScheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** Resources and Configuration, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._updateVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.invalidateVehicleStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntryPoint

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx.getAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.regular.squad.entity.UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.g_eventDispatcher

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

### battle_royale.gui.prb_control.entities.regular.squad.entity.isBattleResultsStateEntered

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.squad.entity.prequeue_storage_getter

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

- battle_royale.gui.prb_control.entities.regular.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyalePlatoonEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntryPoint._doCreate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleVehiclesWatcher - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity._createActionsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity._goToHangar (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity._showUnitActionNames (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity.getQueueType (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity._createActionsHandler (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadEntity._createScheduler (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSubMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx.getID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler._RoyaleScheduler__update (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.RoyaleScheduler.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.BattleRoyaleSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.squad.entity.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.squad.entity.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)