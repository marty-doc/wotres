# comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip
- **Objects:** 99
- **Updated:** 2026-12-02 10:58:23

## Objects

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/tooltips/rank_compatibility_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IComp7Controller", 
    "Optional", 
    "R", 
    "RankCompatibilityTooltip", 
    "RankCompatibilityTooltipModel", 
    "SeasonName", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getSeasonNameEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller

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

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_RankCompatibilityTooltip__comp7Controller", 
    "_RankCompatibilityTooltip__rankRangeRestriction", 
    "_RankCompatibilityTooltip__squadSize", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltip"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getRankRangeRestriction", 
    "getSeasonName", 
    "getSquadSize", 
    "setRankRangeRestriction", 
    "setSeasonName", 
    "setSquadSize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel.getRankRangeRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel.getSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel.setRankRangeRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel.setSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel.setSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.SeasonName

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

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.SeasonName"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.getSeasonNameEnum

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.SeasonName - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel.setRankRangeRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel.getSquadSize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel.getSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel.setSquadSize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel.getRankRangeRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltipModel.setSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.rank_compatibility_tooltip.RankCompatibilityTooltip._onLoading (Runtime class dictionary)