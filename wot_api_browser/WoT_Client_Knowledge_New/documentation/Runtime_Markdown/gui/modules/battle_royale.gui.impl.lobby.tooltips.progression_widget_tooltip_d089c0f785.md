# battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip
- **Objects:** 107
- **Updated:** 2026-12-02 10:57:42

## Objects

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/progression_widget_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "IBRProgressionOnTokensController", 
    "IBattleRoyaleController", 
    "ProgressionModel", 
    "ProgressionStatus", 
    "ProgressionWidgetTooltipView", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "fillProgressionPointsTableModel", 
    "setEventInfo"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.isFinished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.saveCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "eventInfo", 
    "getCurPoints", 
    "getEventInfoType", 
    "getIsCompleted", 
    "getLeaderBoardType", 
    "getPrevPoints", 
    "getPrevStage", 
    "getPrevStagePoints", 
    "getPrevStageProgress", 
    "getStage", 
    "getStagePoints", 
    "getStageProgress", 
    "getStatus", 
    "getTimeTillEnd", 
    "leaderBoard", 
    "onProgressionAnimationCompleted", 
    "setCurPoints", 
    "setIsCompleted", 
    "setPrevPoints", 
    "setPrevStage", 
    "setPrevStagePoints", 
    "setPrevStageProgress", 
    "setStage", 
    "setStagePoints", 
    "setStageProgress", 
    "setStatus", 
    "setTimeTillEnd", 
    "showProgression"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.eventInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getEventInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getLeaderBoardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getPrevStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getPrevStagePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getPrevStageProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getStagePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getStageProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getTimeTillEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.leaderBoard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setPrevStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setPrevStagePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setPrevStageProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setStagePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setStageProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setTimeTillEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionWidgetTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ProgressionWidgetTooltipView__battleRoyale", 
    "_ProgressionWidgetTooltipView__brProgression", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionWidgetTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionWidgetTooltipView"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionWidgetTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionWidgetTooltipView"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings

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

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.fillProgressionPointsTableModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.setEventInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

## Relationships

- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionWidgetTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionWidgetTooltipView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionWidgetTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionWidgetTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionWidgetTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings.flags (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings.proxy (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ViewSettings.model (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionStatus - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionStatus._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setPrevStagePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getPrevStage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getPrevStageProgress (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getTimeTillEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getStageProgress (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getStage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getLeaderBoardType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.leaderBoard (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getIsCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setStageProgress (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setIsCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setStagePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setPrevStage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setStage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setTimeTillEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setPrevStageProgress (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.setPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getStagePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getPrevStagePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_widget_tooltip.ProgressionModel.getCurPoints (Runtime class dictionary)