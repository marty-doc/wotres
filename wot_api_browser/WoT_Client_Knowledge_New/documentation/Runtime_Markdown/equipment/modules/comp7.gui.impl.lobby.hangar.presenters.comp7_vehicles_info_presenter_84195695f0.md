# comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter
- **Objects:** 66
- **Updated:** 2026-12-02 10:58:17

## Objects

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/hangar/presenters/comp7_vehicles_info_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7CoreVehiclesInfoPresenter", 
    "Comp7VehiclesInfoPresenter", 
    "IComp7Controller", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_modeController", 
    "_toModelItem"
  ], 
  "bases": [
    "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7VehiclesInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7VehiclesInfoPresenter__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_modeController"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7VehiclesInfoPresenter._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller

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

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Resources and Configuration

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Social Features and Communication

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Store and Purchases

## Relationships

- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7VehiclesInfoPresenter - **INHERITS** -> comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7VehiclesInfoPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7VehiclesInfoPresenter._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter - **INHERITS** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.presenters.comp7_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._toModelItem (Runtime class dictionary)