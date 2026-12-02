# comp7.gui.impl.lobby.page.comp7_platoon_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.impl.lobby.page.comp7_platoon_presenter
- **Objects:** 138
- **Updated:** 2026-12-02 10:58:20

## Objects

### comp7.gui.impl.lobby.page.comp7_platoon_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/page/comp7_platoon_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Comp7PlatoonPresenter", 
    "IComp7Controller", 
    "IPlatoonController", 
    "PlatoonPresenter", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_Comp7PlatoonPresenter__comp7Controller", 
    "_Comp7PlatoonPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onInventoryUpdate"
  ], 
  "bases": [
    "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller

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

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Security and Validation

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_PlatoonPresenter__appLoader", 
    "_PlatoonPresenter__getPlayerIndex", 
    "_PlatoonPresenter__getTooltip", 
    "_PlatoonPresenter__hangarGuiCtrl", 
    "_PlatoonPresenter__isNotAllowedQueueType", 
    "_PlatoonPresenter__onUpdatePrbControls", 
    "_PlatoonPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "_onInPlatoonAction", 
    "_onLoading", 
    "_onUpdatePlatoon", 
    "createPopOver", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "onUnitSizeChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extendedSquadInfoVo, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._onInPlatoonAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._onUpdatePlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7.gui.impl.lobby.page.comp7_platoon_presenter.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, User Interface

## Relationships

- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._getListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onArenaJoinFailure (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onUnitSizeChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._onInPlatoonAction (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onKickedFromArena (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onKickedFromQueue (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._onUpdatePlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onEnqueueError (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onEnqueued (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.PlatoonPresenter.onDequeued (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter - **INHERITS** -> gui.impl.lobby.page.platoon_presenter.PlatoonPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._onInventoryUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.Comp7PlatoonPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.page.comp7_platoon_presenter.IPlatoonController.getQueueType (Runtime class dictionary)