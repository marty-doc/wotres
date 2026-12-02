# comp7.gui.impl.lobby.role_skill_slot_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/comp7.gui.impl.lobby.role_skill_slot_presenter
- **Objects:** 77
- **Updated:** 2026-12-02 10:58:21

## Objects

### comp7.gui.impl.lobby.role_skill_slot_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/role_skill_slot_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMP7_TOOLTIPS", 
    "Comp7RoleSkillSlotPresenter", 
    "IComp7Controller", 
    "RoleSkillSlotPresenter", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.COMP7_TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.Comp7RoleSkillSlotPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7RoleSkillSlotPresenter__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_modeController", 
    "_roleSkillTooltipId"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.Comp7RoleSkillSlotPresenter._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.Comp7RoleSkillSlotPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.Comp7RoleSkillSlotPresenter._roleSkillTooltipId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.Comp7RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller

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

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_RoleSkillSlotPresenter__getCurrentVehicleRoleEquipmentKey", 
    "_RoleSkillSlotPresenter__getCurrentVehicleRoleSkill", 
    "_RoleSkillSlotPresenter__getCurrentVehicleRoleSkillLevel", 
    "_RoleSkillSlotPresenter__updateRoleSkillSlot", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getVehicle", 
    "_modeController", 
    "_onLoading", 
    "_roleSkillTooltipId", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__updateRoleSkillSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._roleSkillTooltipId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.role_skill_slot_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkillLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__updateRoleSkillSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkill (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._roleSkillTooltipId (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.COMP7_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.role_skill_slot_presenter.Comp7RoleSkillSlotPresenter - **INHERITS** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.role_skill_slot_presenter.Comp7RoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.Comp7RoleSkillSlotPresenter._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.Comp7RoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.Comp7RoleSkillSlotPresenter._roleSkillTooltipId (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.role_skill_slot_presenter.IComp7Controller.isBanned (Runtime property descriptor)