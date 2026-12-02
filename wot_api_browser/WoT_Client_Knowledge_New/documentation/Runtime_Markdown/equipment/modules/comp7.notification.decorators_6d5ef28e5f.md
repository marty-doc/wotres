# comp7.notification.decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.notification.decorators
- **Objects:** 94
- **Updated:** 2026-12-02 10:58:28

## Objects

### comp7.notification.decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/notification/decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Comp7BondEquipmentDecorator", 
    "IComp7Controller", 
    "IItemsCache", 
    "MessageDecorator", 
    "NOTIFICATION_BUTTON_STATE", 
    "NotificationGroup", 
    "NotificationGuiSettings", 
    "absolute_import", 
    "dependency", 
    "g_settings", 
    "hasAvailableOfferTokens"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.Comp7BondEquipmentDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7BondEquipmentDecorator__comp7Controller", 
    "_Comp7BondEquipmentDecorator__getButtonState", 
    "_Comp7BondEquipmentDecorator__itemsCache", 
    "_Comp7BondEquipmentDecorator__onItemsSyncCompleted", 
    "_Comp7BondEquipmentDecorator__updateEntityButtons", 
    "_make", 
    "clear", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__getButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__onItemsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.Comp7BondEquipmentDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.Comp7BondEquipmentDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.Comp7BondEquipmentDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.Comp7BondEquipmentDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.Comp7BondEquipmentDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.Comp7BondEquipmentDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.Comp7BondEquipmentDecorator.isPinned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.Comp7BondEquipmentDecorator.isShouldCountOnlyOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller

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

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Vehicles

### comp7.notification.decorators.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Vehicles

### comp7.notification.decorators.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Vehicles

### comp7.notification.decorators.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Platform and System Integration, Python API and Object Model

### comp7.notification.decorators.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Vehicles

### comp7.notification.decorators.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Vehicles

### comp7.notification.decorators.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Python API and Object Model

### comp7.notification.decorators.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Python API and Object Model

### comp7.notification.decorators.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### comp7.notification.decorators.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Vehicles

### comp7.notification.decorators.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Vehicles

### comp7.notification.decorators.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IComp7Controller"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### comp7.notification.decorators.IItemsCache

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

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IItemsCache"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Vehicles

### comp7.notification.decorators.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IItemsCache"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IItemsCache"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IItemsCache"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IItemsCache"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.IItemsCache"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.decorators.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.MessageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.MessageDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.MessageDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.MessageDecorator.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.MessageDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.MessageDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.MessageDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.NOTIFICATION_BUTTON_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "ENABLED", 
    "HIDDEN", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.NotificationGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### comp7.notification.decorators.NotificationGuiSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_NotificationGuiSettings__customEvent", 
    "_NotificationGuiSettings__validate", 
    "auxData", 
    "decorator", 
    "getCustomEvent", 
    "groupID", 
    "isAlert", 
    "isNotify", 
    "lifeTime", 
    "messageSubtype", 
    "messageType", 
    "onlyNCList", 
    "onlyPopUp", 
    "priorityLevel", 
    "setCustomEvent", 
    "showAt"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Security and Validation, Social Features and Communication

### comp7.notification.decorators.NotificationGuiSettings.getCustomEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### comp7.notification.decorators.NotificationGuiSettings.setCustomEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### comp7.notification.decorators.hasAvailableOfferTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

## Relationships

- comp7.notification.decorators - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.notification.decorators.NotificationGuiSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> comp7.notification.decorators.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- comp7.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> comp7.notification.decorators.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- comp7.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> comp7.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- comp7.notification.decorators.NotificationGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.notification.decorators.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.notification.decorators.IItemsCache - **DECLARES_PROPERTY** -> comp7.notification.decorators.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.notification.decorators.IItemsCache - **DECLARES_PROPERTY** -> comp7.notification.decorators.IItemsCache.items (Runtime property descriptor)
- comp7.notification.decorators.IItemsCache - **DECLARES_PROPERTY** -> comp7.notification.decorators.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.notification.decorators.IItemsCache - **DECLARES_METHOD** -> comp7.notification.decorators.IItemsCache.update (Runtime class dictionary)
- comp7.notification.decorators.IItemsCache - **DECLARES_METHOD** -> comp7.notification.decorators.IItemsCache.fini (Runtime class dictionary)
- comp7.notification.decorators.IItemsCache - **DECLARES_METHOD** -> comp7.notification.decorators.IItemsCache.init (Runtime class dictionary)
- comp7.notification.decorators.IItemsCache - **DECLARES_METHOD** -> comp7.notification.decorators.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.notification.decorators.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.subModes (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.rating (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.bans (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.isElite (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.progression (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.decorators.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.notification.decorators.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.decorators.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.notification.decorators.MessageDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- comp7.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- comp7.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- comp7.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- comp7.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- comp7.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- comp7.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- comp7.notification.decorators.Comp7BondEquipmentDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- comp7.notification.decorators.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.Comp7BondEquipmentDecorator.isPinned (Runtime class dictionary)
- comp7.notification.decorators.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.Comp7BondEquipmentDecorator._make (Runtime class dictionary)
- comp7.notification.decorators.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.Comp7BondEquipmentDecorator.getSavedData (Runtime class dictionary)
- comp7.notification.decorators.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.Comp7BondEquipmentDecorator.clear (Runtime class dictionary)
- comp7.notification.decorators.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.Comp7BondEquipmentDecorator.getType (Runtime class dictionary)
- comp7.notification.decorators.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__onItemsSyncCompleted (Runtime class dictionary)
- comp7.notification.decorators.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.Comp7BondEquipmentDecorator.getGroup (Runtime class dictionary)
- comp7.notification.decorators.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__getButtonState (Runtime class dictionary)
- comp7.notification.decorators.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.Comp7BondEquipmentDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- comp7.notification.decorators.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.decorators.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__updateEntityButtons (Runtime class dictionary)
- comp7.notification.decorators.NOTIFICATION_BUTTON_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)