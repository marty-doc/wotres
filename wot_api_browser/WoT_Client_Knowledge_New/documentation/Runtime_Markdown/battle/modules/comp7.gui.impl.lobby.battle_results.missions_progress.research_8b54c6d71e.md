# comp7.gui.impl.lobby.battle_results.missions_progress.research

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.impl.lobby.battle_results.missions_progress.research
- **Objects:** 72
- **Updated:** 2026-12-02 10:58:14

## Objects

### comp7.gui.impl.lobby.battle_results.missions_progress.research

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/research.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Comp7VehicleProgressHelper", 
    "IComp7Controller", 
    "VehicleProgressHelper", 
    "absolute_import", 
    "dependency", 
    "division", 
    "getComp7DossierStats", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.research.Comp7VehicleProgressHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7VehicleProgressHelper__comp7Ctrl", 
    "_getAvgVehicleXp"
  ], 
  "bases": [
    "gui.battle_results.progress.research.VehicleProgressHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.research.Comp7VehicleProgressHelper._getAvgVehicleXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.Comp7VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleProgressHelper__avgVehicleXp", 
    "_VehicleProgressHelper__getAvgBattles2NewSkill", 
    "_VehicleProgressHelper__getAvgBattles2Unlock", 
    "_VehicleProgressHelper__getBonusSkillsAmount", 
    "_VehicleProgressHelper__unlocks", 
    "_VehicleProgressHelper__vehTypeCompDescr", 
    "_VehicleProgressHelper__vehicle", 
    "_VehicleProgressHelper__vehicleXp", 
    "_getAvgVehicleXp", 
    "_itemsCache", 
    "_lobbyContext", 
    "clear", 
    "getNewSkilledTankmen", 
    "getReady2UnlockItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2NewSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avgTmanXp, tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper._VehicleProgressHelper__getBonusSkillsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanToCheck, skillsCountBefore, skillsCountAfter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper._getAvgVehicleXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper.getNewSkilledTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmenXps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper.getReady2UnlockItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleBattleXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.research.getComp7DossierStats

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

## Relationships

- comp7.gui.impl.lobby.battle_results.missions_progress.research.Comp7VehicleProgressHelper - **INHERITS** -> gui.battle_results.progress.research.VehicleProgressHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.Comp7VehicleProgressHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.Comp7VehicleProgressHelper._getAvgVehicleXp (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.research - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper.getNewSkilledTankmen (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2Unlock (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper._getAvgVehicleXp (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper.getReady2UnlockItems (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2NewSkill (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.research.VehicleProgressHelper._VehicleProgressHelper__getBonusSkillsAmount (Runtime class dictionary)