# battle_royale.gui.impl.lobby.views.progression_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.progression_view
- **Objects:** 210
- **Updated:** 2026-12-02 10:57:45

## Objects

### battle_royale.gui.impl.lobby.views.progression_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/progression_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "EventInfoModel", 
    "IBRProgressionOnTokensController", 
    "IBattleRoyaleController", 
    "IEventsCache", 
    "ONE_DAY", 
    "ONE_MINUTE", 
    "ProgressLevelModel", 
    "ProgressionState", 
    "ProgressionView", 
    "ProgressionViewModel", 
    "ProxyCurrencyTooltipView", 
    "R", 
    "SimpleNotifier", 
    "SubModelPresenter", 
    "TOOLTIPS_CONSTANTS", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "createTooltipData", 
    "dependency", 
    "event_dispatcher", 
    "getBonusPacker", 
    "getEventUIDataPacker", 
    "getServerUTCTime", 
    "needToUpdateQuestsInModel", 
    "packBonusModelAndTooltipData", 
    "round_py2_style_int", 
    "setEventInfo", 
    "sortQuestsByProgressionPointBonus", 
    "time_utils"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel._getDailyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel._getDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel._getTillTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel._getWeeklyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel.getDailyProgressResetTimeDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController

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

### battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.isFinished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.saveCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getRewards", 
    "getRewardsType", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPLETED", 
    "INPROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_ProgressionView__bonuses", 
    "_ProgressionView__markAsVisited", 
    "_ProgressionView__notifier", 
    "_ProgressionView__onClose", 
    "_ProgressionView__onPollServerTime", 
    "_ProgressionView__onSyncCompleted", 
    "_ProgressionView__restartNotifier", 
    "_ProgressionView__setBattleQuestTimeLeft", 
    "_ProgressionView__stopNotification", 
    "_ProgressionView__tooltipData", 
    "_ProgressionView__updateBattleQuestsCards", 
    "_ProgressionView__updateBattleQuestsIfNeeded", 
    "_ProgressionView__updateMissionVisitedArray", 
    "_ProgressionView__updateModel", 
    "_ProgressionView__updateProgression", 
    "_ProgressionView__updateProgressionPoints", 
    "_ProgressionView__updateQuestTimer", 
    "_UPDATE_TIMER_DELAY", 
    "_getEvents", 
    "battleRoyale", 
    "brProgression", 
    "createToolTip", 
    "createToolTipContent", 
    "eventsCache", 
    "finalize", 
    "getParentWindow", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__markAsVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__onPollServerTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__restartNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__setBattleQuestTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleQuestsModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Social Features and Communication

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateBattleQuestsCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleQuestsModel, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateBattleQuestsIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleQuestsModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateMissionVisitedArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionVisitedArray, questsIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, pointsData, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateProgressionPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateQuestTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_initialize", 
    "battleQuests", 
    "eventInfo", 
    "getBattleQuestsType", 
    "getCalendarTooltipId", 
    "getCurProgressPoints", 
    "getEndTimestamp", 
    "getEventInfoType", 
    "getPointsForLevel", 
    "getPrevProgressPoints", 
    "getProgressLevels", 
    "getProgressLevelsType", 
    "getServerTimestamp", 
    "getStartTimestamp", 
    "getState", 
    "onClose", 
    "pollServerTime", 
    "setCalendarTooltipId", 
    "setCurProgressPoints", 
    "setEndTimestamp", 
    "setPointsForLevel", 
    "setPrevProgressPoints", 
    "setProgressLevels", 
    "setServerTimestamp", 
    "setStartTimestamp", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.battleQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.eventInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getBattleQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getCalendarTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getCurProgressPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getEventInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getPrevProgressPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getProgressLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getProgressLevelsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getServerTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getStartTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setCalendarTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setCurProgressPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setPrevProgressPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setProgressLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setServerTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setStartTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.ProxyCurrencyTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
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

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.ProxyCurrencyTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProxyCurrencyTooltipView"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.ProxyCurrencyTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.ProxyCurrencyTooltipView"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.progression_view.R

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

### battle_royale.gui.impl.lobby.views.progression_view.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SimpleNotifier"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Social Features and Communication

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Python API and Object Model

### battle_royale.gui.impl.lobby.views.progression_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.getBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.getEventUIDataPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.needToUpdateQuestsInModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests, questsInModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.progression_view.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.setEventInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.progression_view.sortQuestsByProgressionPointBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

## Relationships

- battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel.setRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel.getRewardsType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressLevelModel.getRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel._getDateTimeString (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel.getTimerMsg (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel._getTillTimeString (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel._getStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProxyCurrencyTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.ProxyCurrencyTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProxyCurrencyTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProxyCurrencyTooltipView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.ProxyCurrencyTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.SimpleNotifier - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__restartNotifier (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.getParentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateProgression (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__stopNotification (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.getTooltipData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateMissionVisitedArray (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__onSyncCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateBattleQuestsCards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__onClose (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__onPollServerTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__markAsVisited (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateProgressionPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__setBattleQuestTimeLeft (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateQuestTimer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateBattleQuestsIfNeeded (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionView._ProgressionView__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getPrevProgressPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getEndTimestamp (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setCalendarTooltipId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setCurProgressPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getProgressLevels (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getProgressLevelsType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setPointsForLevel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getServerTimestamp (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setEndTimestamp (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setServerTimestamp (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setPrevProgressPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getStartTimestamp (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.battleQuests (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getPointsForLevel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getCalendarTooltipId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setProgressLevels (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.setStartTimestamp (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getBattleQuestsType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionViewModel.getCurProgressPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.dailyQuests (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.prefetcher (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getAllQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.questsProgress (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getCompensation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.isStarted (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.start (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.stop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getActionEntities (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getAllEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getRentAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getItemAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.parentView (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.ProgressionState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.ProgressionState._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.progression_view.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.progression_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)