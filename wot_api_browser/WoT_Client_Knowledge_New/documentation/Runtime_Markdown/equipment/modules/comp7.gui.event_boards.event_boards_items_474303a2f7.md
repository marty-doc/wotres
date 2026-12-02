# comp7.gui.event_boards.event_boards_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.event_boards.event_boards_items
- **Objects:** 116
- **Updated:** 2026-12-02 10:58:04

## Objects

### comp7.gui.event_boards.event_boards_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/event_boards/event_boards_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AggregatedDailyData", 
    "BattleUnitTypeData", 
    "Comp7LeaderBoard", 
    "Comp7PlayerProgression", 
    "DailyData", 
    "DailyVehicleData", 
    "IComp7Controller", 
    "IItemsCache", 
    "IPlayerProgression", 
    "LeaderBoard", 
    "_dateStrToDatetime", 
    "absolute_import", 
    "datetime", 
    "descriptor", 
    "division", 
    "first", 
    "getComp7DossierStats", 
    "getPlayerDivisionByDvsnID", 
    "getRankEnumValue", 
    "isDataSchemaValid", 
    "math", 
    "reprSlots", 
    "time_utils", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.AggregatedDailyData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_AggregatedDailyData__allDaysData", 
    "_AggregatedDailyData__getMaxAchievedRank", 
    "_AggregatedDailyData__getMaxDayAndRating", 
    "_comp7Ctrl", 
    "maxAchievedRank", 
    "maxRating", 
    "maxRatingDay"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.AggregatedDailyData._AggregatedDailyData__getMaxAchievedRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.AggregatedDailyData"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.AggregatedDailyData._AggregatedDailyData__getMaxDayAndRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.AggregatedDailyData"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.BattleUnitTypeData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "platoon", 
    "solo", 
    "superPlatoon", 
    "total"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "EXPECTED_FIELDS_META", 
    "_Comp7LeaderBoard__CUSTOM_EXPECTED_FIELDS_META", 
    "getLastEliteUserPosition", 
    "getLastEliteUserRating", 
    "getRecordsCount", 
    "setData"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.LeaderBoard"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.getLastEliteUserPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.getLastEliteUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.getRecordsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData, leaderboardID, infoType, leaderboardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Comp7PlayerProgression__getBusinessDate", 
    "_Comp7PlayerProgression__isPrimeHourBefore", 
    "_DAYS_FIELD", 
    "_EXPECTED_DAY_FIELDS", 
    "_EXPECTED_META_FIELDS", 
    "_EXPECTED_ROOT_FIELDS", 
    "_EXPECTED_VEHICLE_FIELDS", 
    "_META_FIELD", 
    "_comp7Ctrl", 
    "_isDataStructureValid", 
    "_itemsCache", 
    "aggregatedDailyData", 
    "allDaysData", 
    "getSeasonStats", 
    "getTop3SeasonVehicles", 
    "getVehicleSeasonStats", 
    "lastUpdateTime", 
    "todayIndex"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.IPlayerProgression"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression._Comp7PlayerProgression__getBusinessDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dt, ranksConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression._Comp7PlayerProgression__isPrimeHourBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hour)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression._isDataStructureValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.aggregatedDailyData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.allDaysData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.getSeasonStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.getTop3SeasonVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.getVehicleSeasonStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.lastUpdateTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.todayIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.DailyData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_DailyData__getSortedTopDailyVehiclesCDs", 
    "_itemsCache", 
    "avgDmgDealt", 
    "avgPrestige", 
    "dataPerVehicle", 
    "date", 
    "dayIndex", 
    "dayPlayerRank", 
    "dayRatingPlayerDivision", 
    "diffRatingPoints", 
    "inactivityPenalty", 
    "isQualification", 
    "lastActivityPoints", 
    "lastDivision", 
    "lastRatingPoints", 
    "maxDamage", 
    "maxDamageVehicle", 
    "maxDivisionIndex", 
    "maxPlayerRank", 
    "maxPrestigePoints", 
    "maxPrestigePointsVehicle", 
    "maxRatingPoints", 
    "topVehiclesCDs", 
    "totalBattles", 
    "totalDamage", 
    "totalDrawCount", 
    "totalLossCount", 
    "totalPlatoonBattles", 
    "totalPrestigePoints", 
    "totalSoloBattles", 
    "totalSuperPlatoonBattles", 
    "totalWinsCount", 
    "winsEfficiency"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.DailyData._DailyData__getSortedTopDailyVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.DailyData"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### comp7.gui.event_boards.event_boards_items.DailyVehicleData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "avgDamage", 
    "avgDamageAssisted", 
    "avgPrestigePoints", 
    "battleCountDrawPerUnitType", 
    "battleCountLossPerUnitType", 
    "battleCountWinPerUnitType", 
    "battleLengthTotalSecondsPerUnitType", 
    "damageEfficiency", 
    "damageReceivedPerUnitType", 
    "dayIndex", 
    "firstBattleTimestampsPerUnitType", 
    "fragsEfficiency", 
    "fragsPerUnitType", 
    "lastBattleTimestampsPerUnitType", 
    "prestigePoints", 
    "totalAssistedPerUnitType", 
    "totalBattles", 
    "totalDamagePerUnitType", 
    "totalDeathsPerUnitType", 
    "totalPlatoonBattles", 
    "totalSoloBattles", 
    "totalSuperPlatoonBattles", 
    "vehicleCD", 
    "winsEfficiency"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### comp7.gui.event_boards.event_boards_items.IComp7Controller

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

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers

### comp7.gui.event_boards.event_boards_items.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.event_boards.event_boards_items.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.event_boards.event_boards_items.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.event_boards.event_boards_items.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Events and Handlers

### comp7.gui.event_boards.event_boards_items.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Events and Handlers

### comp7.gui.event_boards.event_boards_items.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### comp7.gui.event_boards.event_boards_items.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.event_boards.event_boards_items.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.event_boards.event_boards_items.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### comp7.gui.event_boards.event_boards_items.IItemsCache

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

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### comp7.gui.event_boards.event_boards_items.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.event_boards.event_boards_items.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.IPlayerProgression

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_isDataStructureValid", 
    "fromRawData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.IPlayerProgression._isDataStructureValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IPlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.IPlayerProgression.fromRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rawData, eventID, leaderboardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.IPlayerProgression"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.LeaderBoard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CALCULATION_METHODS_EXPECTED_FIELDS", 
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_DATA", 
    "EXPECTED_FIELDS_META", 
    "EXPECTED_FIELDS_META_REWARDS", 
    "_LeaderBoard__isDataStructureValid", 
    "getExcelItems", 
    "getLastLeaderboardRecalculationTS", 
    "getLeaderboardID", 
    "getLeaderboardType", 
    "getNextLeaderboardRecalculationTS", 
    "getPageNumber", 
    "getPagesAmount", 
    "getRecalculationInterval", 
    "getRewards", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.LeaderBoard._LeaderBoard__isDataStructureValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData, infoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getExcelItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getLastLeaderboardRecalculationTS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getNextLeaderboardRecalculationTS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getPageNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getPagesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getRecalculationInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.LeaderBoard.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7.gui.event_boards.event_boards_items.LeaderBoard.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData, leaderboardID, infoType, leaderboardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.event_boards.event_boards_items.LeaderBoard"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items._dateStrToDatetime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.descriptor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (class_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Python API and Object Model, XML and Game Configuration

### comp7.gui.event_boards.event_boards_items.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.getComp7DossierStats

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.getPlayerDivisionByDvsnID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.getRankEnumValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (division)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.isDataSchemaValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (expectedFields, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.reprSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.event_boards.event_boards_items.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

## Relationships

- comp7.gui.event_boards.event_boards_items.IPlayerProgression - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.IPlayerProgression - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IPlayerProgression._isDataStructureValid (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IPlayerProgression - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IPlayerProgression.fromRawData (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items - **IMPORTS** -> datetime (Runtime module namespace reference)
- comp7.gui.event_boards.event_boards_items.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IItemsCache.items (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IItemsCache - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IItemsCache.update (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IItemsCache - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IItemsCache - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IItemsCache.init (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IItemsCache - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression - **INHERITS** -> gui.event_boards.event_boards_items.IPlayerProgression (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.lastUpdateTime (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.aggregatedDailyData (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression._Comp7PlayerProgression__getBusinessDate (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.getTop3SeasonVehicles (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.todayIndex (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.getVehicleSeasonStats (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression._isDataStructureValid (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression._Comp7PlayerProgression__isPrimeHourBefore (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.getSeasonStats (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.Comp7PlayerProgression.allDaysData (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard - **INHERITS** -> gui.event_boards.event_boards_items.LeaderBoard (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.getRecordsCount (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.getLastEliteUserRating (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.getLastEliteUserPosition (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.Comp7LeaderBoard.setData (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.BattleUnitTypeData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.DailyData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.DailyData - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.DailyData._DailyData__getSortedTopDailyVehiclesCDs (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.event_boards.event_boards_items.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.event_boards.event_boards_items - **IMPORTS** -> math (Runtime module namespace reference)
- comp7.gui.event_boards.event_boards_items - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.event_boards.event_boards_items.AggregatedDailyData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.AggregatedDailyData - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.AggregatedDailyData._AggregatedDailyData__getMaxDayAndRating (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.AggregatedDailyData - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.AggregatedDailyData._AggregatedDailyData__getMaxAchievedRank (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.DailyVehicleData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.LeaderBoard - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardID (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.LeaderBoard._LeaderBoard__isDataStructureValid (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.LeaderBoard.setData (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.LeaderBoard.getLastLeaderboardRecalculationTS (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.LeaderBoard.getExcelItems (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.LeaderBoard.getRecalculationInterval (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.LeaderBoard.getRewards (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardType (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.LeaderBoard.getNextLeaderboardRecalculationTS (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.LeaderBoard.getPagesAmount (Runtime class dictionary)
- comp7.gui.event_boards.event_boards_items.LeaderBoard - **DECLARES_METHOD** -> comp7.gui.event_boards.event_boards_items.LeaderBoard.getPageNumber (Runtime class dictionary)