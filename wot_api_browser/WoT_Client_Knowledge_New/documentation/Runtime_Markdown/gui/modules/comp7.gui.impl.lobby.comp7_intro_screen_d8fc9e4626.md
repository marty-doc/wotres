# comp7.gui.impl.lobby.comp7_intro_screen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.comp7_intro_screen
- **Objects:** 105
- **Updated:** 2026-12-02 10:58:16

## Objects

### comp7.gui.impl.lobby.comp7_intro_screen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/comp7_intro_screen.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "COMP7_TOOLTIPS", 
    "Comp7IntroScreen", 
    "IComp7Controller", 
    "IntroScreen", 
    "IntroScreenModel", 
    "SeasonName", 
    "SeasonState", 
    "YearState", 
    "absolute_import", 
    "dependency", 
    "updateComp7LastSeason"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.COMP7_TOOLTIPS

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_Comp7IntroScreen__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_modeController", 
    "_modelClazz", 
    "_onLoaded", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_updateData", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._calendarDayTooltipID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._modelClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._seasonNameClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._yearStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_IntroScreen__addListeners", 
    "_IntroScreen__onClose", 
    "_IntroScreen__onPollServerTime", 
    "_IntroScreen__onStatusUpdated", 
    "_IntroScreen__removeListeners", 
    "_IntroScreen__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_finalize", 
    "_modeController", 
    "_modelClazz", 
    "_onLoading", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_updateData", 
    "_yearStateClazz", 
    "createToolTip", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__onPollServerTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__onStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._calendarDayTooltipID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._modelClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._seasonNameClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._yearStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen"
}

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getQualificationBattlesCount", 
    "getScheduleInfoType", 
    "getVehicleLevels", 
    "getVehicleLevelsType", 
    "onClose", 
    "scheduleInfo", 
    "setQualificationBattlesCount", 
    "setVehicleLevels"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getQualificationBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getScheduleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getVehicleLevelsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.scheduleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.setQualificationBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.setVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.comp7_intro_screen.SeasonName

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.SeasonName"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.SeasonState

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.SeasonState._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.SeasonState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.comp7_intro_screen.YearState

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.comp7_intro_screen.YearState._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.comp7_intro_screen.YearState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.comp7_intro_screen.updateComp7LastSeason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__onStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__onPollServerTime (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._modelClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._yearStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreen._IntroScreen__addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen - **INHERITS** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._modelClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._yearStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.Comp7IntroScreen._onLoaded (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_intro_screen.YearState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.YearState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.YearState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.SeasonName - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.SeasonState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.SeasonState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.SeasonState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.COMP7_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.scheduleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getVehicleLevelsType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getScheduleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.setQualificationBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.setVehicleLevels (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getVehicleLevels (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_intro_screen.IntroScreenModel.getQualificationBattlesCount (Runtime class dictionary)