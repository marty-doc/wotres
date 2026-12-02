# comp7.notification.actions_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.notification.actions_handlers
- **Objects:** 147
- **Updated:** 2026-12-02 10:58:28

## Objects

### comp7.notification.actions_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/notification/actions_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "Comp7OpenPunishmentWindowHandler", 
    "FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA", 
    "IComp7Controller", 
    "ICustomizationService", 
    "IHangarSpaceSwitchController", 
    "MetaRootViews", 
    "NOTIFICATION_TYPE", 
    "NavigationDisabledActionHandler", 
    "OpenBondEquipmentSelection", 
    "OpenComp7ShopHandler", 
    "PENALTY_TYPES", 
    "_OpenPunishmentWindowHandler", 
    "absolute_import", 
    "comp7_prb_helpers", 
    "dependency", 
    "shared_events", 
    "showComp7AllRewardsSelectionWindow", 
    "showComp7BanWindow", 
    "showComp7MetaRootTab"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.Comp7OpenPunishmentWindowHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers._OpenPunishmentWindowHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### comp7.notification.actions_handlers.Comp7OpenPunishmentWindowHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.Comp7OpenPunishmentWindowHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### comp7.notification.actions_handlers.FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_TIME", 
    "ARENA_TYPE_ID", 
    "BAN_DURATION", 
    "COMP7_IS_QUALIFICATION", 
    "COMP7_PENALTY", 
    "IS_AFK_VIOLATION", 
    "PENALTY_TYPE", 
    "PUNISHMENT_REASON"
  ], 
  "bases": []
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller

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

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.actions_handlers.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.actions_handlers.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.actions_handlers.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Platform and System Integration

### comp7.notification.actions_handlers.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.actions_handlers.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.actions_handlers.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Events and Handlers

### comp7.notification.actions_handlers.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Events and Handlers

### comp7.notification.actions_handlers.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.actions_handlers.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.actions_handlers.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.actions_handlers.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.actions_handlers.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Hangar and Garage

### comp7.notification.actions_handlers.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Events and Handlers, Hangar and Garage

### comp7.notification.actions_handlers.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### comp7.notification.actions_handlers.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Progression and Economy

### comp7.notification.actions_handlers.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Missions and Objectives

### comp7.notification.actions_handlers.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Missions and Objectives

### comp7.notification.actions_handlers.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Events and Handlers, Hangar and Garage

### comp7.notification.actions_handlers.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Missions and Objectives

### comp7.notification.actions_handlers.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Missions and Objectives

### comp7.notification.actions_handlers.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Progression and Economy

### comp7.notification.actions_handlers.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Graphics and Rendering

### comp7.notification.actions_handlers.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Graphics and Rendering

### comp7.notification.actions_handlers.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.IHangarSpaceSwitchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.IHangarSpaceSwitchController.hangarSpaceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IHangarSpaceSwitchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.IHangarSpaceSwitchController.lockHangarOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.IHangarSpaceSwitchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Hangar and Garage, Social Features and Communication

### comp7.notification.actions_handlers.MetaRootViews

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

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### comp7.notification.actions_handlers.MetaRootViews._member_type_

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
  "owner_class": "comp7.notification.actions_handlers.MetaRootViews"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Social Features and Communication

### comp7.notification.actions_handlers.NOTIFICATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.NavigationDisabledActionHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_NavigationDisabledActionHandler__showMessage", 
    "_canNavigate", 
    "doAction", 
    "handleAction", 
    "prbDispatcher"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.NavigationDisabledActionHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.NavigationDisabledActionHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.OpenBondEquipmentSelection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.OpenBondEquipmentSelection.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.OpenBondEquipmentSelection"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.OpenBondEquipmentSelection.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.OpenBondEquipmentSelection"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.OpenBondEquipmentSelection.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.OpenBondEquipmentSelection"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.OpenComp7ShopHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_OpenComp7ShopHandler__comp7Controller", 
    "_OpenComp7ShopHandler__customizationService", 
    "_OpenComp7ShopHandler__goToShop", 
    "_OpenComp7ShopHandler__onC11nVisibilityChanged", 
    "_OpenComp7ShopHandler__onSpaceUpdated", 
    "_OpenComp7ShopHandler__spaceSwitchController", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.actions_handlers.OpenComp7ShopHandler._OpenComp7ShopHandler__goToShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.OpenComp7ShopHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.actions_handlers.OpenComp7ShopHandler._OpenComp7ShopHandler__onC11nVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isC11nVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.OpenComp7ShopHandler"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.actions_handlers.OpenComp7ShopHandler._OpenComp7ShopHandler__onSpaceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.OpenComp7ShopHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.actions_handlers.OpenComp7ShopHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.OpenComp7ShopHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.actions_handlers.OpenComp7ShopHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.OpenComp7ShopHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.actions_handlers.OpenComp7ShopHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.OpenComp7ShopHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.actions_handlers.PENALTY_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BAN", 
    "PENALTY", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers.PENALTY_TYPES._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers.PENALTY_TYPES"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.actions_handlers._OpenPunishmentWindowHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### comp7.notification.actions_handlers._OpenPunishmentWindowHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers._OpenPunishmentWindowHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### comp7.notification.actions_handlers._OpenPunishmentWindowHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers._OpenPunishmentWindowHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### comp7.notification.actions_handlers._OpenPunishmentWindowHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.actions_handlers._OpenPunishmentWindowHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### comp7.notification.actions_handlers.showComp7AllRewardsSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.actions_handlers.showComp7BanWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### comp7.notification.actions_handlers.showComp7MetaRootTab

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

## Relationships

- comp7.notification.actions_handlers.NavigationDisabledActionHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- comp7.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers.NavigationDisabledActionHandler.doAction (Runtime class dictionary)
- comp7.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate (Runtime class dictionary)
- comp7.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers.NavigationDisabledActionHandler.handleAction (Runtime class dictionary)
- comp7.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage (Runtime class dictionary)
- comp7.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher (Runtime property descriptor)
- comp7.notification.actions_handlers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.fini (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.init (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getItems (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> comp7.notification.actions_handlers.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.notification.actions_handlers.IHangarSpaceSwitchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.notification.actions_handlers.IHangarSpaceSwitchController - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- comp7.notification.actions_handlers.IHangarSpaceSwitchController - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenBondEquipmentSelection - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- comp7.notification.actions_handlers.OpenBondEquipmentSelection - **DECLARES_METHOD** -> comp7.notification.actions_handlers.OpenBondEquipmentSelection.doAction (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenBondEquipmentSelection - **DECLARES_METHOD** -> comp7.notification.actions_handlers.OpenBondEquipmentSelection.getActions (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenBondEquipmentSelection - **DECLARES_METHOD** -> comp7.notification.actions_handlers.OpenBondEquipmentSelection.getNotType (Runtime class dictionary)
- comp7.notification.actions_handlers.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.notification.actions_handlers._OpenPunishmentWindowHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- comp7.notification.actions_handlers._OpenPunishmentWindowHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers._OpenPunishmentWindowHandler.getActions (Runtime class dictionary)
- comp7.notification.actions_handlers._OpenPunishmentWindowHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers._OpenPunishmentWindowHandler.handleAction (Runtime class dictionary)
- comp7.notification.actions_handlers._OpenPunishmentWindowHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers._OpenPunishmentWindowHandler.getNotType (Runtime class dictionary)
- comp7.notification.actions_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.notification.actions_handlers.OpenComp7ShopHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- comp7.notification.actions_handlers.OpenComp7ShopHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers.OpenComp7ShopHandler.getActions (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenComp7ShopHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers.OpenComp7ShopHandler.doAction (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenComp7ShopHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers.OpenComp7ShopHandler._OpenComp7ShopHandler__onC11nVisibilityChanged (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenComp7ShopHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers.OpenComp7ShopHandler._OpenComp7ShopHandler__onSpaceUpdated (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenComp7ShopHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers.OpenComp7ShopHandler.getNotType (Runtime class dictionary)
- comp7.notification.actions_handlers.OpenComp7ShopHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers.OpenComp7ShopHandler._OpenComp7ShopHandler__goToShop (Runtime class dictionary)
- comp7.notification.actions_handlers - **IMPORTS** -> comp7.gui.prb_control.entities.comp7_prb_helpers (Runtime module namespace reference)
- comp7.notification.actions_handlers - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.notification.actions_handlers.PENALTY_TYPES - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.notification.actions_handlers.PENALTY_TYPES - **DECLARES_METHOD** -> comp7.notification.actions_handlers.PENALTY_TYPES._member_type_ (Runtime class dictionary)
- comp7.notification.actions_handlers.Comp7OpenPunishmentWindowHandler - **INHERITS** -> notification.actions_handlers._OpenPunishmentWindowHandler (Runtime class __bases__)
- comp7.notification.actions_handlers.Comp7OpenPunishmentWindowHandler - **DECLARES_METHOD** -> comp7.notification.actions_handlers.Comp7OpenPunishmentWindowHandler.handleAction (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.notification.actions_handlers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.rating (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.bans (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.progression (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.actions_handlers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.notification.actions_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.actions_handlers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.notification.actions_handlers.MetaRootViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.notification.actions_handlers.MetaRootViews - **DECLARES_METHOD** -> comp7.notification.actions_handlers.MetaRootViews._member_type_ (Runtime class dictionary)