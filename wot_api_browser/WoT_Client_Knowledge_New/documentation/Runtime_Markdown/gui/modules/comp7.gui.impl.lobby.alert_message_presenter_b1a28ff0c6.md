# comp7.gui.impl.lobby.alert_message_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.alert_message_presenter
- **Objects:** 112
- **Updated:** 2026-12-02 10:58:13

## Objects

### comp7.gui.impl.lobby.alert_message_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/alert_message_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AlertMessageModel", 
    "AlertMessagePresenter", 
    "IComp7Controller", 
    "PeriodType", 
    "State", 
    "ViewComponent", 
    "absolute_import", 
    "backport", 
    "comp7_events", 
    "dependency", 
    "fillIntsArray", 
    "g_currentVehicle", 
    "replaceNoneKwargsModel", 
    "round_py2_style_int", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBanTimeleftInSeconds", 
    "getLevels", 
    "getLevelsType", 
    "getMinVehiclesRequired", 
    "getStartEventDateTime", 
    "getState", 
    "onClick", 
    "setBanTimeleftInSeconds", 
    "setLevels", 
    "setMinVehiclesRequired", 
    "setStartEventDateTime", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getBanTimeleftInSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getLevelsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getMinVehiclesRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getStartEventDateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.setBanTimeleftInSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.setLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.setMinVehiclesRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.setStartEventDateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_AlertMessagePresenter__comp7Controller", 
    "_AlertMessagePresenter__getAlertState", 
    "_AlertMessagePresenter__onClick", 
    "_AlertMessagePresenter__updateAlertData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__getAlertState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__updateAlertData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller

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

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.alert_message_presenter.PeriodType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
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

### comp7.gui.impl.lobby.alert_message_presenter.PeriodType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.PeriodType"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BAN", 
    "CEASEFIREAVAILABLE", 
    "CEASEFIREUNAVAILABLE", 
    "MODEOFFLINE", 
    "NONE", 
    "NOTENOUGHVEHICLES", 
    "NOVEHICLES", 
    "PREANNOUNCE", 
    "QUALIFICATION", 
    "SEASONEND", 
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

### comp7.gui.impl.lobby.alert_message_presenter.State._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.State"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.alert_message_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.alert_message_presenter.fillIntsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (numbers, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.alert_message_presenter.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.alert_message_presenter.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.alert_message_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.alert_message_presenter - **IMPORTS** -> comp7.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.gui.impl.lobby.alert_message_presenter.PeriodType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.alert_message_presenter.PeriodType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.PeriodType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._initChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent.dependencies (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._setChild (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._registerChild (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._constructChild (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._getRoot (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent.dependents (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._getChild (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.State - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.alert_message_presenter.State - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.State._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getLevelsType (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.setStartEventDateTime (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.setMinVehiclesRequired (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getLevels (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getStartEventDateTime (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.setBanTimeleftInSeconds (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getBanTimeleftInSeconds (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.getMinVehiclesRequired (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.setLevels (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessageModel.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__onClick (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._getCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__getAlertState (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__updateAlertData (Runtime class dictionary)
- comp7.gui.impl.lobby.alert_message_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)