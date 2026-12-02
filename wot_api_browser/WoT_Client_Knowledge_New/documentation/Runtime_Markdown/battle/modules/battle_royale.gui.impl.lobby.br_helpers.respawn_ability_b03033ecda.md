# battle_royale.gui.impl.lobby.br_helpers.respawn_ability

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.br_helpers.respawn_ability
- **Objects:** 44
- **Updated:** 2026-12-02 10:57:42

## Objects

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/br_helpers/respawn_ability.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "IBattleRoyaleController", 
    "RespawnAbility", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_RespawnAbility__brController", 
    "_getParams", 
    "getPlatoonRespawnPeriod", 
    "getPlatoonTimeToResurrect", 
    "getSoloRespawnPeriod"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility._getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility.getPlatoonRespawnPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility.getPlatoonTimeToResurrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility.getSoloRespawnPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.impl.lobby.br_helpers.respawn_ability - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility.getPlatoonTimeToResurrect (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility.getSoloRespawnPeriod (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility._getParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.RespawnAbility.getPlatoonRespawnPeriod (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.respawn_ability.IBattleRoyaleController.getStats (Runtime class dictionary)