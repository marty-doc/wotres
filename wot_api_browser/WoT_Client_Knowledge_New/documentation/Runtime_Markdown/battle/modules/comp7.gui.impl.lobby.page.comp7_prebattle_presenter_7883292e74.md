# comp7.gui.impl.lobby.page.comp7_prebattle_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.impl.lobby.page.comp7_prebattle_presenter
- **Objects:** 99
- **Updated:** 2026-12-02 10:58:20

## Objects

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/page/comp7_prebattle_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Comp7PrebattlePresenter", 
    "IComp7Controller", 
    "IItemsCache", 
    "PrebattlePresenter", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.Comp7PrebattlePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_Comp7PrebattlePresenter__comp7Controller", 
    "_Comp7PrebattlePresenter__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_update"
  ], 
  "bases": [
    "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.Comp7PrebattlePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.Comp7PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.Comp7PrebattlePresenter._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.Comp7PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller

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

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_PrebattlePresenter__connectionMgr", 
    "_PrebattlePresenter__getBattleStatus", 
    "_PrebattlePresenter__lobbyContext", 
    "_PrebattlePresenter__onControlsDisable", 
    "_PrebattlePresenter__onControlsEnable", 
    "_PrebattlePresenter__onSetPrebattleCoolDown", 
    "_PrebattlePresenter__onUpdatePrbControls", 
    "_PrebattlePresenter__platoonCtrl", 
    "_PrebattlePresenter__processMMActiveTestConfirm", 
    "_PrebattlePresenter__setBattleButtonAlwaysOn", 
    "_PrebattlePresenter__setStates", 
    "_PrebattlePresenter__setVehicleInfo", 
    "_PrebattlePresenter__startBattleHandler", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onAction", 
    "_onArenaCreated", 
    "_onLoading", 
    "_onPlatoonMembersUpdate", 
    "_onPrebattleUpdate", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__getBattleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsDisable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__startBattleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._onArenaCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._onPlatoonMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._onPrebattleUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.page.comp7_prebattle_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.Comp7PrebattlePresenter - **INHERITS** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.Comp7PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.Comp7PrebattlePresenter._update (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.Comp7PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.Comp7PrebattlePresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._getListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__startBattleHandler (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._onPlatoonMembersUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._onAction (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._onPrebattleUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onArenaJoinFailure (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setVehicleInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onKickedFromArena (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsDisable (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onKickedFromQueue (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._onArenaCreated (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onEnqueueError (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsEnable (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setStates (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onEnqueued (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__getBattleStatus (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_prebattle_presenter.PrebattlePresenter.onDequeued (Runtime class dictionary)