# comp7.arena_components.comp7_equipment_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.arena_components.comp7_equipment_component
- **Objects:** 74
- **Updated:** 2026-12-02 10:57:59

## Objects

### comp7.arena_components.comp7_equipment_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/arena_components/comp7_equipment_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Comp7CoreEquipmentComponent", 
    "Comp7EquipmentComponent", 
    "IComp7Controller", 
    "_AoeHealEffect", 
    "_Comp7AoeHealEffect", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AOE_HEAL_EFFECT", 
    "_Comp7CoreEquipmentComponent__clear", 
    "_Comp7CoreEquipmentComponent__onVehicleFeedbackReceived", 
    "_Comp7CoreEquipmentComponent__sessionProvider", 
    "_Comp7CoreEquipmentComponent__updateAoeEffect", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value, effectClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.arena_components.comp7_equipment_component.Comp7EquipmentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_AOE_HEAL_EFFECT"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.arena_components.comp7_equipment_component.Comp7EquipmentComponent._AOE_HEAL_EFFECT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.Comp7EquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller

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

### comp7.arena_components.comp7_equipment_component.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7.arena_components.comp7_equipment_component.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.arena_components.comp7_equipment_component.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.arena_components.comp7_equipment_component.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Modes and Scenarios, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Crew and Skills, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Crew and Skills, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Crew and Skills, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Crew and Skills, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Crew and Skills, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Modes and Scenarios, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.arena_components.comp7_equipment_component.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7.arena_components.comp7_equipment_component.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Crew and Skills, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Crew and Skills, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Crew and Skills, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### comp7.arena_components.comp7_equipment_component.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Modes and Scenarios, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.arena_components.comp7_equipment_component.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.arena_components.comp7_equipment_component.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.arena_components.comp7_equipment_component.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7.arena_components.comp7_equipment_component._AoeHealEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPath", 
    "_updateRadius"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component._Effect"
  ]
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### comp7.arena_components.comp7_equipment_component._AoeHealEffect._getPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component._AoeHealEffect"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, File System and Packages

### comp7.arena_components.comp7_equipment_component._AoeHealEffect._updateRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, root, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.arena_components.comp7_equipment_component._AoeHealEffect"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### comp7.arena_components.comp7_equipment_component._Comp7AoeHealEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7AoeHealEffect__comp7Controller", 
    "_modeController"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect"
  ]
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### comp7.arena_components.comp7_equipment_component._Comp7AoeHealEffect._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.arena_components.comp7_equipment_component._Comp7AoeHealEffect"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Modes and Scenarios, Visual Effects

## Relationships

- comp7.arena_components.comp7_equipment_component._AoeHealEffect - **INHERITS** -> comp7_core.arena_components.comp7_core_equipment_component._Effect (Runtime class __bases__)
- comp7.arena_components.comp7_equipment_component._AoeHealEffect - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component._AoeHealEffect._getPath (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component._AoeHealEffect - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component._AoeHealEffect._updateRadius (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component._Comp7AoeHealEffect - **INHERITS** -> comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect (Runtime class __bases__)
- comp7.arena_components.comp7_equipment_component._Comp7AoeHealEffect - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component._Comp7AoeHealEffect._modeController (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.subModes (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.rating (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.bans (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isElite (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.progression (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.IComp7Controller - **DECLARES_PROPERTY** -> comp7.arena_components.comp7_equipment_component.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.arena_components.comp7_equipment_component.Comp7EquipmentComponent - **INHERITS** -> comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent (Runtime class __bases__)
- comp7.arena_components.comp7_equipment_component.Comp7EquipmentComponent - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.Comp7EquipmentComponent._AOE_HEAL_EFFECT (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__clear (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent.activate (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent.deactivate (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived (Runtime class dictionary)
- comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7.arena_components.comp7_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect (Runtime class dictionary)