# comp7.gui.impl.lobby.schedule_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.schedule_presenter
- **Objects:** 109
- **Updated:** 2026-12-02 10:58:21

## Objects

### comp7.gui.impl.lobby.schedule_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/schedule_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "COMP7_TOOLTIPS", 
    "IComp7Controller", 
    "IGlobalListener", 
    "ScheduleInfoModel", 
    "SchedulePresenter", 
    "SeasonName", 
    "SeasonState", 
    "ViewComponent", 
    "YearState", 
    "absolute_import", 
    "comp7_core_model_helpers", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.COMP7_TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling, Vehicles

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling, Vehicles

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling, Vehicles

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling, Vehicles

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling, Vehicles

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling, Vehicles

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling, Vehicles

### comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.schedule_presenter.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.schedule_presenter.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getSeasonType", 
    "getTooltipId", 
    "getYearType", 
    "season", 
    "setTooltipId", 
    "year"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel.getSeasonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel.getYearType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel.season

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel.year

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SchedulePresenter__addListeners", 
    "_SchedulePresenter__comp7Controller", 
    "_SchedulePresenter__onScheduleUpdated", 
    "_SchedulePresenter__removeListeners", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter._SchedulePresenter__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter._SchedulePresenter__onScheduleUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter._SchedulePresenter__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.SeasonName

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

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.SeasonName"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.SeasonState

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

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.SeasonState._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.SeasonState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.schedule_presenter.YearState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "FINISHED", 
    "NOTSTARTED", 
    "OFFSEASON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.schedule_presenter.YearState._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.schedule_presenter.YearState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Timers and Scheduling

## Relationships

- comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter._SchedulePresenter__removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter._SchedulePresenter__addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.SchedulePresenter._SchedulePresenter__onScheduleUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter - **IMPORTS** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel.getTooltipId (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel.season (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel.getYearType (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel.getSeasonType (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel.setTooltipId (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.ScheduleInfoModel.year (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._initChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent.dependencies (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._setChild (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._registerChild (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._constructChild (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._getRoot (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent.dependents (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._getChild (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.SeasonName - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.SeasonState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.SeasonState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.SeasonState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.schedule_presenter.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.schedule_presenter.COMP7_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.YearState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.schedule_presenter.YearState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.schedule_presenter.YearState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.schedule_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)