# battle_royale.gui.prb_control.entities.regular.pre_queue.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.prb_control.entities.regular.pre_queue.permissions
- **Objects:** 44
- **Updated:** 2026-12-02 10:57:47

## Objects

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BattleRoyalePermissions", 
    "IBattleRoyaleController", 
    "PreQueuePermissions", 
    "PrimeTimeStatus", 
    "absolute_import", 
    "dependency", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PrimeTimeStatus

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

## Relationships

- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)