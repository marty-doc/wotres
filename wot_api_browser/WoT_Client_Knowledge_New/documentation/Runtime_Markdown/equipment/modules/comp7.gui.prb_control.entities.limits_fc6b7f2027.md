# comp7.gui.prb_control.entities.limits

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.prb_control.entities.limits
- **Objects:** 101
- **Updated:** 2026-12-02 10:58:25

## Objects

### comp7.gui.prb_control.entities.limits

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/prb_control/entities/limits.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "Comp7TrainingLimits", 
    "Comp7TrainingVehicleLimits", 
    "IComp7Controller", 
    "ITeamLimit", 
    "LimitsCollection", 
    "MaxPlayersNumber", 
    "ObserverInTeamIsValid", 
    "PREBATTLE_MAX_OBSERVERS_IN_TEAM", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_ROSTER", 
    "PREBATTLE_TYPE", 
    "ROLE_TYPE", 
    "TeamAllPlayersReady", 
    "TeamIsValid", 
    "TeamNoPlayersInBattle", 
    "TrainingVehicleIsValid", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "getVehicleType", 
    "prb_getters", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.Comp7TrainingLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.limits.LimitsCollection"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7.gui.prb_control.entities.limits.Comp7TrainingVehicleLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7TrainingVehicleLimits__comp7Controller", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.training.legacy.limits.TrainingVehicleIsValid"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.Comp7TrainingVehicleLimits.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.Comp7TrainingVehicleLimits"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.IComp7Controller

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

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### comp7.gui.prb_control.entities.limits.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.prb_control.entities.limits.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7.gui.prb_control.entities.limits.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7.gui.prb_control.entities.limits.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### comp7.gui.prb_control.entities.limits.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.prb_control.entities.limits.ITeamLimit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.ITeamLimit.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.ITeamLimit"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.LimitsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getEntity", 
    "clear", 
    "isMaxCountValid", 
    "isTeamValid", 
    "isTeamsValid", 
    "isVehicleValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.LimitsCollection._getEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.LimitsCollection"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### comp7.gui.prb_control.entities.limits.LimitsCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.LimitsCollection"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.LimitsCollection.isMaxCountValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, assigned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.LimitsCollection"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.LimitsCollection.isTeamValid

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.LimitsCollection"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.LimitsCollection.isTeamsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.LimitsCollection"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.LimitsCollection.isVehicleValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.LimitsCollection"
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.MaxPlayersNumber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_MaxPlayersNumber__getPlayerRolesNumber", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.MaxPlayersNumber._MaxPlayersNumber__getPlayerRolesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.MaxPlayersNumber"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.MaxPlayersNumber.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.MaxPlayersNumber"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ObserverInTeamIsValid__isAllObservers", 
    "check", 
    "itemsCache"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid._ObserverInTeamIsValid__isAllObservers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, accountsInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### comp7.gui.prb_control.entities.limits.PREBATTLE_MAX_OBSERVERS_IN_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION.getVehClassTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION.inVehClassLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, search)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.prb_control.entities.limits.PREBATTLE_ROSTER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.limits.PREBATTLE_ROSTER.getRange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.PREBATTLE_ROSTER"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.limits.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.prb_control.entities.limits.ROLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.TeamAllPlayersReady

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_TeamAllPlayersReady__isPlayerNotReady", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.TeamAllPlayersReady._TeamAllPlayersReady__isPlayerNotReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.TeamAllPlayersReady"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.TeamAllPlayersReady.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.TeamAllPlayersReady"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.TeamIsValid

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.TeamIsValid.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.TeamIsValid"
}

**Additional Topics:** User Interface

### comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_TeamNoPlayersInBattle__isPlayerInBattle", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.prb_control.entities.limits.TrainingVehicleIsValid

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.VehicleIsValid"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.TrainingVehicleIsValid.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.limits.TrainingVehicleIsValid"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.g_currentVehicle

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

**Additional Topics:** User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.getVehicleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### comp7.gui.prb_control.entities.limits.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- comp7.gui.prb_control.entities.limits.PREBATTLE_ROSTER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.PREBATTLE_ROSTER - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.Comp7TrainingLimits - **INHERITS** -> gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.TrainingVehicleIsValid - **INHERITS** -> gui.prb_control.entities.base.limits.VehicleIsValid (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.TrainingVehicleIsValid - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.TrainingVehicleIsValid.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.MaxPlayersNumber - **INHERITS** -> gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.MaxPlayersNumber - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.MaxPlayersNumber._MaxPlayersNumber__getPlayerRolesNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.MaxPlayersNumber - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.MaxPlayersNumber.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.ITeamLimit - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.ITeamLimit - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.ITeamLimit.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- comp7.gui.prb_control.entities.limits.Comp7TrainingVehicleLimits - **INHERITS** -> gui.prb_control.entities.training.legacy.limits.TrainingVehicleIsValid (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.Comp7TrainingVehicleLimits - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.Comp7TrainingVehicleLimits.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.TeamIsValid - **INHERITS** -> gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.TeamIsValid - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.TeamIsValid.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle - **INHERITS** -> gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.TeamAllPlayersReady - **INHERITS** -> gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.TeamAllPlayersReady - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.TeamAllPlayersReady._TeamAllPlayersReady__isPlayerNotReady (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.TeamAllPlayersReady - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.TeamAllPlayersReady.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.limits.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.LimitsCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.LimitsCollection - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.LimitsCollection.isTeamsValid (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.LimitsCollection - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.LimitsCollection.clear (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.LimitsCollection - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.LimitsCollection.isVehicleValid (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.LimitsCollection - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.LimitsCollection._getEntity (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.LimitsCollection - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.LimitsCollection.isTeamValid (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.LimitsCollection - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.LimitsCollection.isMaxCountValid (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid - **INHERITS** -> gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid._ObserverInTeamIsValid__isAllObservers (Runtime class dictionary)