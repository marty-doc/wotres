# comp7.gui.impl.lobby.tooltips.progression_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.tooltips.progression_tooltip
- **Objects:** 116
- **Updated:** 2026-12-02 10:58:23

## Objects

### comp7.gui.impl.lobby.tooltips.progression_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/tooltips/progression_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "IComp7Controller", 
    "ProgressionTooltip", 
    "ProgressionTooltipModel", 
    "R", 
    "SeasonName", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "comp7_model_helpers", 
    "comp7_qualification_helpers", 
    "comp7_shared", 
    "dependency", 
    "getSeasonNameEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ProgressionTooltip__comp7Controller", 
    "_ProgressionTooltip__updateData", 
    "_ProgressionTooltip__updateProgressionData", 
    "_ProgressionTooltip__updateQualificationdata", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._ProgressionTooltip__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._ProgressionTooltip__updateProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._ProgressionTooltip__updateQualificationdata

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "divisionInfo", 
    "getCurrentScore", 
    "getDivisionInfoType", 
    "getEarnedRankInactivityPerBattle", 
    "getHasRankInactivity", 
    "getQualificationModelType", 
    "getRank", 
    "getRankInactivityCount", 
    "getRankInactivityPointsCount", 
    "getSeasonName", 
    "getTopPercentage", 
    "qualificationModel", 
    "setCurrentScore", 
    "setEarnedRankInactivityPerBattle", 
    "setHasRankInactivity", 
    "setRank", 
    "setRankInactivityCount", 
    "setRankInactivityPointsCount", 
    "setSeasonName", 
    "setTopPercentage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.divisionInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getCurrentScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getDivisionInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getEarnedRankInactivityPerBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getHasRankInactivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getQualificationModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getRankInactivityCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getRankInactivityPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getTopPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.qualificationModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setCurrentScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setEarnedRankInactivityPerBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setHasRankInactivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setRankInactivityCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setRankInactivityPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setTopPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.progression_tooltip.SeasonName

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.SeasonName"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.progression_tooltip.getSeasonNameEnum

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._ProgressionTooltip__updateProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._ProgressionTooltip__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._ProgressionTooltip__updateQualificationdata (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setEarnedRankInactivityPerBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getQualificationModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.qualificationModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getDivisionInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.divisionInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setRankInactivityPointsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getEarnedRankInactivityPerBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getRankInactivityPointsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_tooltip - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_tooltip - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.SeasonName - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isBanned (Runtime property descriptor)