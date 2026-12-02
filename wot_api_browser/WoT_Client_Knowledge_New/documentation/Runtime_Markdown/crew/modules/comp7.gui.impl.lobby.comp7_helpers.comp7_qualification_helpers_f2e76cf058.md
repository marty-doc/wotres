# comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers
- **Objects:** 71
- **Updated:** 2026-12-02 10:58:16

## Objects

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_qualification_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_STATES", 
    "BattleState", 
    "BattleStatuses", 
    "IComp7Controller", 
    "QualificationBattle", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "setQualificationBattles", 
    "setQualificationInfo", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.BattleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFEAT", 
    "INPROGRESS", 
    "NOTPLAYED", 
    "VICTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.BattleState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.BattleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.BattleStatuses

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DESERTER", 
    "FINISHED_RANGE", 
    "FINISHED_WITH_ERROR", 
    "LOSE", 
    "STARTED", 
    "STARTED_RANGE", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getState", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.setQualificationBattles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qualificationArray)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.setQualificationInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.BattleStatuses - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.BattleState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.BattleState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.BattleState._member_type_ (Runtime class dictionary)