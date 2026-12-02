# gui.prb_control.entities.ranked.pre_queue.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.ranked.pre_queue.actions_validator
- **Objects:** 101
- **Updated:** 2026-12-02 11:15:31

## Objects

### gui.prb_control.entities.ranked.pre_queue.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/ranked/pre_queue/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "IRankedBattlesController", 
    "PreQueueActionsValidator", 
    "PrimeTimeValidator", 
    "RankedActionsValidator", 
    "RankedPrimeTimeValidator", 
    "RankedVehicleValidator", 
    "dependency", 
    "g_currentVehicle"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedPrimeTimeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_RankedPrimeTimeValidator__rankedController", 
    "_getController"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedPrimeTimeValidator._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedPrimeTimeValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedVehicleValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_RankedVehicleValidator__rankedController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedVehicleValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedVehicleValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.ranked.pre_queue.actions_validator.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Vehicles

## Relationships

- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedVehicleValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedVehicleValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedVehicleValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator._getController (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedPrimeTimeValidator - **INHERITS** -> gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedPrimeTimeValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedPrimeTimeValidator._getController (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)