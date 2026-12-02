# comp7.gui.prb_control.entities.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.prb_control.entities.scheduler
- **Objects:** 77
- **Updated:** 2026-12-02 10:58:26

## Objects

### comp7.gui.prb_control.entities.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/prb_control/entities/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseScheduler", 
    "BigWorld", 
    "Comp7Scheduler", 
    "IComp7Controller", 
    "LeavePrbAction", 
    "PrimeTimeStatus", 
    "R", 
    "SystemMessages", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_eventDispatcher", 
    "prbDispatcherProperty"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.BaseScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.BaseScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.BaseScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7Scheduler__checkLeave", 
    "_Comp7Scheduler__doLeave", 
    "_Comp7Scheduler__update", 
    "comp7Controller", 
    "fini", 
    "init", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler._Comp7Scheduler__checkLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.Comp7Scheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler._Comp7Scheduler__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.Comp7Scheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler._Comp7Scheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.Comp7Scheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.Comp7Scheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.Comp7Scheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.Comp7Scheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller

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

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.LeavePrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.scheduler.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

## Relationships

- comp7.gui.prb_control.entities.scheduler - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.Comp7Scheduler._Comp7Scheduler__checkLeave (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.Comp7Scheduler._Comp7Scheduler__update (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.Comp7Scheduler._Comp7Scheduler__doLeave (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.Comp7Scheduler.prbDispatcher (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.Comp7Scheduler.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.Comp7Scheduler.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.LeavePrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler.BaseScheduler - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler.BaseScheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.BaseScheduler.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.BaseScheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.BaseScheduler.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.prb_control.entities.scheduler - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.prb_control.entities.scheduler - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.scheduler.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- comp7.gui.prb_control.entities.scheduler.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)