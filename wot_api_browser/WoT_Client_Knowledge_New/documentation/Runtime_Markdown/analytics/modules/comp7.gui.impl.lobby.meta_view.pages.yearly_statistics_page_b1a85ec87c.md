# comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page
- **Objects:** 128
- **Updated:** 2026-12-02 10:58:19

## Objects

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/yearly_statistics_page.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "Constants", 
    "IComp7Controller", 
    "IItemsCache", 
    "MetaRootViews", 
    "PageSubModelPresenter", 
    "SEASONS_NUMBERS_BY_NAME", 
    "SeasonName", 
    "SeasonState", 
    "YearlyStatisticsModel", 
    "YearlyStatisticsPage", 
    "YearlyStatisticsSeasonModel", 
    "absolute_import", 
    "comp7_shared", 
    "dependency", 
    "division", 
    "findFirst", 
    "g_clientUpdateManager", 
    "getComp7DossierStats", 
    "seasonPointsCodeBySeasonNumber", 
    "setSeasonInfo", 
    "showComp7SeasonStatisticsScreen", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.Constants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "NOT_AVAILABLE_STATISTIC_VALUE", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.Constants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.Constants"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Entities and Components

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Entities and Components

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Entities and Components

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.MetaRootViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.MetaRootViews._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.MetaRootViews"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.PageSubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "pageId"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.PageSubModelPresenter.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.PageSubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.SeasonName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.SeasonName"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.SeasonState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "END", 
    "ENDSOON", 
    "JUSTSTARTED", 
    "NOTSTARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.SeasonState._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.SeasonState"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getSeasonCards", 
    "getSeasonCardsType", 
    "onGoToSeasonStatistics", 
    "setSeasonCards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel.getSeasonCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel.getSeasonCardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel.setSeasonCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_YearlyStatisticsPage__comp7Controller", 
    "_YearlyStatisticsPage__fillSeasonCard", 
    "_YearlyStatisticsPage__getBattlesCountValue", 
    "_YearlyStatisticsPage__getRatingValue", 
    "_YearlyStatisticsPage__invalidateCurrentSeasonCard", 
    "_YearlyStatisticsPage__isSeasonPointsReceived", 
    "_YearlyStatisticsPage__itemsCache", 
    "_YearlyStatisticsPage__onDossierReceived", 
    "_YearlyStatisticsPage__onGoToSeasonStatistics", 
    "_YearlyStatisticsPage__onRatingUpdated", 
    "_YearlyStatisticsPage__setPlayerStatistics", 
    "_YearlyStatisticsPage__updateSeasonModels", 
    "_getEvents", 
    "finalize", 
    "initialize", 
    "pageId", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__fillSeasonCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonCard, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__getBattlesCountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (season, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__getRatingValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hasRankReceived, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__invalidateCurrentSeasonCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Equipment and Consumables, Security and Validation

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__isSeasonPointsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__onDossierReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__onGoToSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__onRatingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__setPlayerStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonStatisticsModel, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__updateSeasonModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage.pageId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "getDivision", 
    "getHasRankReceived", 
    "getHasStatisticsCalculated", 
    "getRank", 
    "getRating", 
    "getSeasonType", 
    "getSingleBattlesCount", 
    "getSingleBattlesWinRate", 
    "getSuperPlatoonBattlesCount", 
    "getSuperPlatoonBattlesWinRate", 
    "season", 
    "setDivision", 
    "setHasRankReceived", 
    "setHasStatisticsCalculated", 
    "setRank", 
    "setRating", 
    "setSingleBattlesCount", 
    "setSingleBattlesWinRate", 
    "setSuperPlatoonBattlesCount", 
    "setSuperPlatoonBattlesWinRate"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getHasRankReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getHasStatisticsCalculated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getSeasonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getSingleBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getSingleBattlesWinRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getSuperPlatoonBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getSuperPlatoonBattlesWinRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.season

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setHasRankReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setHasStatisticsCalculated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setSingleBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setSingleBattlesWinRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setSuperPlatoonBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setSuperPlatoonBattlesWinRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.getComp7DossierStats

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.seasonPointsCodeBySeasonNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.setSeasonInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.showComp7SeasonStatisticsScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **INHERITS** -> comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__onGoToSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__invalidateCurrentSeasonCard (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__fillSeasonCard (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__getBattlesCountValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__isSeasonPointsReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__setPlayerStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__onDossierReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__updateSeasonModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__getRatingValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsPage._YearlyStatisticsPage__onRatingUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel.getSeasonCards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel.getSeasonCardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel.setSeasonCards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.SeasonName - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.SeasonState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.SeasonState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.SeasonState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.PageSubModelPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.PageSubModelPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.PageSubModelPresenter.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.MetaRootViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.MetaRootViews - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.MetaRootViews._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getHasRankReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getSingleBattlesWinRate (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.season (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getSeasonType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getSuperPlatoonBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getSingleBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setHasStatisticsCalculated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setDivision (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setSuperPlatoonBattlesWinRate (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getHasStatisticsCalculated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setSuperPlatoonBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setHasRankReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getDivision (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setSingleBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.setSingleBattlesWinRate (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.YearlyStatisticsSeasonModel.getSuperPlatoonBattlesWinRate (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.Constants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.Constants - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page.Constants._initialize (Runtime class dictionary)