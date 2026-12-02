# battle_royale.gui.game_control.br_season_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.game_control.br_season_provider
- **Objects:** 41
- **Updated:** 2026-12-02 10:57:37

## Objects

### battle_royale.gui.game_control.br_season_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/game_control/br_season_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GameSeasonType", 
    "IBattleRoyaleController", 
    "absolute_import", 
    "dependency", 
    "registerBRSeasonProviderHandler", 
    "registerSeasonProviderHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.GameSeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "EPIC", 
    "EVENT_BATTLES", 
    "GRINCH", 
    "MAPBOX", 
    "NONE", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController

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

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.br_season_provider.registerBRSeasonProviderHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.br_season_provider.registerSeasonProviderHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonType, seasonControllerHandler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- battle_royale.gui.game_control.br_season_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.game_control.br_season_provider.GameSeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.br_season_provider.IBattleRoyaleController.getStats (Runtime class dictionary)