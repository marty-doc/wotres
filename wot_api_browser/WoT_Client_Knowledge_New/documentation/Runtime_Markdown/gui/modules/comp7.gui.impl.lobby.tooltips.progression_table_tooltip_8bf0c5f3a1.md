# comp7.gui.impl.lobby.tooltips.progression_table_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.tooltips.progression_table_tooltip
- **Objects:** 112
- **Updated:** 2026-12-02 10:58:23

## Objects

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/tooltips/progression_table_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "IComp7Controller", 
    "ProgressionItemModel", 
    "ProgressionTableTooltip", 
    "ProgressionTableTooltipModel", 
    "R", 
    "SeasonName", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "comp7_model_helpers", 
    "comp7_shared", 
    "dependency", 
    "getSeasonNameEnum", 
    "meta_view_helper"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller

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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getHasRankInactivity", 
    "setHasRankInactivity"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.progression_item_base_model.ProgressionItemBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel.getHasRankInactivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel.setHasRankInactivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ProgressionTableTooltip__comp7Controller", 
    "_ProgressionTableTooltip__setupRanksTable", 
    "_ProgressionTableTooltip__updateTooltipProgressionData", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._ProgressionTableTooltip__setupRanksTable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._ProgressionTableTooltip__updateTooltipProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getCurrentScore", 
    "getEarnedRankInactivityPerBattle", 
    "getItems", 
    "getItemsType", 
    "getRankInactivityCount", 
    "getRankInactivityPointsCount", 
    "getSeasonName", 
    "setCurrentScore", 
    "setEarnedRankInactivityPerBattle", 
    "setItems", 
    "setRankInactivityCount", 
    "setRankInactivityPointsCount", 
    "setSeasonName"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.meta_view.progression_base_model.ProgressionBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getCurrentScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getEarnedRankInactivityPerBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getRankInactivityCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getRankInactivityPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setCurrentScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setEarnedRankInactivityPerBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setRankInactivityCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setRankInactivityPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.R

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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.SeasonName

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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.SeasonName"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl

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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings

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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.getSeasonNameEnum

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- comp7.gui.impl.lobby.tooltips.progression_table_tooltip - **IMPORTS** -> comp7.gui.impl.lobby.meta_view.meta_view_helper (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._ProgressionTableTooltip__updateTooltipProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._ProgressionTableTooltip__setupRanksTable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **INHERITS** -> comp7.gui.impl.gen.view_models.views.lobby.meta_view.progression_base_model.ProgressionBaseModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setEarnedRankInactivityPerBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getItemsType (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setItems (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setRankInactivityPointsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getEarnedRankInactivityPerBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getRankInactivityPointsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.SeasonName - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel - **INHERITS** -> comp7.gui.impl.gen.view_models.views.lobby.progression_item_base_model.ProgressionItemBaseModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel.getHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel.setHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isBanned (Runtime property descriptor)