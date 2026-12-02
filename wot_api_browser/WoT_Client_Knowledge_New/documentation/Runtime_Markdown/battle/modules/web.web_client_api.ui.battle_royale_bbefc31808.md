# web.web_client_api.ui.battle_royale

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/web.web_client_api.ui.battle_royale
- **Objects:** 46
- **Updated:** 2026-12-02 11:23:46

## Objects

### web.web_client_api.ui.battle_royale

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/battle_royale.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IBattleRoyaleController", 
    "OpenBattleRoyaleHangarMixin", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "QUEUE_TYPE", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "g_prbLoader", 
    "showHangar", 
    "w2c"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Entities and Components, Vehicles

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "battleRoyaleController", 
    "selectBRMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin.selectBRMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### web.web_client_api.ui.battle_royale.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.ui.battle_royale.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.ui.battle_royale.QUEUE_TYPE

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking

### web.web_client_api.ui.battle_royale.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.ui.battle_royale.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### web.web_client_api.ui.battle_royale.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- web.web_client_api.ui.battle_royale.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.battle_royale.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.battle_royale.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.battle_royale - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.fightClick (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getQuests (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_PROPERTY** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getModeState (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.isActive (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.IBattleRoyaleController.getStats (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin - **DECLARES_METHOD** -> web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin.selectBRMode (Runtime class dictionary)