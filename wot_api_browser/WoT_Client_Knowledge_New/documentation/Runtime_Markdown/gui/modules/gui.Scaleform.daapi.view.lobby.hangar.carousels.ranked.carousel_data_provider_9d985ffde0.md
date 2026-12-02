# gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:28

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/ranked/carousel_data_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BattlePassCarouselDataProvider", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IRankedBattlesController", 
    "R", 
    "RankedCarouselDataProvider", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "Vehicle", 
    "absolute_import", 
    "dependency", 
    "getUnsuitable2queueTooltip"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildVehicle", 
    "_isBattlePassHidden", 
    "battlePassController"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider._isBattlePassHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController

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

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.R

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

**Additional Topics:** Hangar and Garage, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Crew and Skills, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Crew and Skills, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Crew and Skills, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Crew and Skills, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Crew and Skills, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.getUnsuitable2queueTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validationResult, resPath, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider._isBattlePassHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.BattlePassCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider._isSuitableForQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.carousel_data_provider.RankedCarouselDataProvider._buildVehicle (Runtime class dictionary)