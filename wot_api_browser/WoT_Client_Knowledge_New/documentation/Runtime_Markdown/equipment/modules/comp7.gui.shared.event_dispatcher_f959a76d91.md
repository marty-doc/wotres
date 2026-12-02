# comp7.gui.shared.event_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.shared.event_dispatcher
- **Objects:** 201
- **Updated:** 2026-12-02 10:58:27

## Objects

### comp7.gui.shared.event_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/shared/event_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "IComp7Controller", 
    "IGuiLoader", 
    "IHangarSpaceSwitchController", 
    "IIngameTournamentController", 
    "INotificationWindowController", 
    "MetaRootViews", 
    "OptionalBlocks", 
    "R", 
    "Window", 
    "WindowNotificationCommand", 
    "_logger", 
    "absolute_import", 
    "checkSpaceAndShowShop", 
    "dependency", 
    "ifPrbNavigationEnabled", 
    "logging", 
    "showComp7AllRewardsSelectionWindow", 
    "showComp7BanWindow", 
    "showComp7InfoPage", 
    "showComp7IntroScreen", 
    "showComp7MetaRootTab", 
    "showComp7NoVehiclesScreen", 
    "showComp7OLSScreen", 
    "showComp7PrimeTimeWindow", 
    "showComp7PurchaseDialog", 
    "showComp7QualificationRewardsScreen", 
    "showComp7RanksRewardsScreen", 
    "showComp7SeasonStatisticsScreen", 
    "showComp7SeasonVehiclesStatisticsView", 
    "showComp7SelectedRewardsScreen", 
    "showComp7ShopPage", 
    "showComp7StylePreview", 
    "showComp7TokensRewardsScreen", 
    "showComp7VehicleBanWindow", 
    "showComp7VehiclePreview", 
    "showComp7WCIScreen", 
    "showComp7WeeklyQuestsRewardsSelectionWindow", 
    "showComp7WhatsNewScreen", 
    "showComp7YearlyRewardsScreen", 
    "showComp7YearlyRewardsSelectionWindow", 
    "showOlsInfoPage", 
    "showOlsOfferGiftsWindow", 
    "showTournamentInfoPage", 
    "showWciInfoPage", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller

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

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### comp7.gui.shared.event_dispatcher.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers

### comp7.gui.shared.event_dispatcher.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### comp7.gui.shared.event_dispatcher.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.shared.event_dispatcher.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.shared.event_dispatcher.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.shared.event_dispatcher.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.shared.event_dispatcher.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.shared.event_dispatcher.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### comp7.gui.shared.event_dispatcher.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Events and Handlers

### comp7.gui.shared.event_dispatcher.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Events and Handlers

### comp7.gui.shared.event_dispatcher.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### comp7.gui.shared.event_dispatcher.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.shared.event_dispatcher.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.shared.event_dispatcher.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### comp7.gui.shared.event_dispatcher.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Resources and Configuration

### comp7.gui.shared.event_dispatcher.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Localization and Text

### comp7.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Logging and Diagnostics

### comp7.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Events and Handlers, Platform and System Integration

### comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController.hangarSpaceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController.lockHangarOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### comp7.gui.shared.event_dispatcher.IIngameTournamentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentShowmatch", 
    "getIsIntroSeen", 
    "getNextShowmatch", 
    "getOfferGiftsToken", 
    "getTokenStoreOpeningTime", 
    "getTournamentShowmatchPeriod", 
    "getTournamentState", 
    "isTournamentAvailable", 
    "onTournamentEntryPointUpdated", 
    "onTournamentWGCGDataUpdated", 
    "openOfferGifts", 
    "openShop", 
    "requestTournamentWGCGData", 
    "setIsIntroSeen"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getCurrentShowmatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getIsIntroSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getNextShowmatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getOfferGiftsToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getTokenStoreOpeningTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getTournamentShowmatchPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.getTournamentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.isTournamentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.openOfferGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType, overrideOnBackCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.openShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.requestTournamentWGCGData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Events and Handlers

### comp7.gui.shared.event_dispatcher.IIngameTournamentController.setIsIntroSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.INotificationWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Matchmaker and Matchmaking

### comp7.gui.shared.event_dispatcher.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.MetaRootViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.MetaRootViews._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.MetaRootViews"
}

**Additional Topics:** User Interface, Events and Handlers, Localization and Text

### comp7.gui.shared.event_dispatcher.OptionalBlocks

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "BUYING_PANEL", 
    "CLOSE_BUTTON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.R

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

**Additional Topics:** XML and Game Configuration, Events and Handlers, User Interface, Resources and Configuration

### comp7.gui.shared.event_dispatcher.Window

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "_Window__attachToContent", 
    "_Window__attachToDecorator", 
    "_Window__detachFromContent", 
    "_Window__detachFromDecorator", 
    "_Window__em", 
    "_Window__isFocused", 
    "_Window__isReady", 
    "_Window__isShown", 
    "_Window__onContentStatusChanged", 
    "_Window__onDecoratorStatusChanged", 
    "_Window__showingStatus", 
    "_Window__windowStatus", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cPositionChanged", 
    "_cReady", 
    "_cResized", 
    "_cShowingStatusChanged", 
    "_cWindowStatusChanged", 
    "_finalize", 
    "_getDecoratorViewModel", 
    "_initialize", 
    "_onContentReady", 
    "_onContentReleased", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onFocus", 
    "_onHidden", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "canBeClosed", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "getName", 
    "globalPosition", 
    "hide", 
    "isFocused", 
    "isHidden", 
    "isModal", 
    "isReady", 
    "layer", 
    "load", 
    "modalityFlag", 
    "onFocusChanged", 
    "onPositionChanged", 
    "onReady", 
    "onShowingStatusChanged", 
    "onSizeChanged", 
    "onStatusChanged", 
    "parent", 
    "position", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "showingStatus", 
    "size", 
    "stateFlag", 
    "tryFocus", 
    "typeFlag", 
    "uniqueID", 
    "windowFlags", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._Window__attachToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._Window__attachToDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers, Python API and Object Model

### comp7.gui.shared.event_dispatcher.Window._Window__detachFromContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._Window__detachFromDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers, Python API and Object Model

### comp7.gui.shared.event_dispatcher.Window._Window__onContentStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._Window__onDecoratorStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers, Python API and Object Model

### comp7.gui.shared.event_dispatcher.Window._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._cPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._cResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._cWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### comp7.gui.shared.event_dispatcher.Window._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._getDecoratorViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface

### comp7.gui.shared.event_dispatcher.Window._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._onContentReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers, Python API and Object Model

### comp7.gui.shared.event_dispatcher.Window._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers, Python API and Object Model

### comp7.gui.shared.event_dispatcher.Window._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers, Python API and Object Model

### comp7.gui.shared.event_dispatcher.Window.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Damage and Destruction, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.globalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.modalityFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.resetLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.setDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, decorator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers, Python API and Object Model

### comp7.gui.shared.event_dispatcher.Window.setLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.stateFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.tryFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.typeFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.Window.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.event_dispatcher.Window"
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### comp7.gui.shared.event_dispatcher.WindowNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### comp7.gui.shared.event_dispatcher._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### comp7.gui.shared.event_dispatcher.checkSpaceAndShowShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### comp7.gui.shared.event_dispatcher.ifPrbNavigationEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.showComp7AllRewardsSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### comp7.gui.shared.event_dispatcher.showComp7BanWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.showComp7InfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.showComp7IntroScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.showComp7MetaRootTab

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.showComp7NoVehiclesScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### comp7.gui.shared.event_dispatcher.showComp7OLSScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.showComp7PrimeTimeWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.showComp7PurchaseDialog

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Store and Purchases

### comp7.gui.shared.event_dispatcher.showComp7QualificationRewardsScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Crew and Skills, Events and Handlers, Progression and Economy

### comp7.gui.shared.event_dispatcher.showComp7RanksRewardsScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### comp7.gui.shared.event_dispatcher.showComp7SeasonStatisticsScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.showComp7SeasonVehiclesStatisticsView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (closeCallback=, vehicleCD=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, User Interface, Events and Handlers, Vehicles

### comp7.gui.shared.event_dispatcher.showComp7SelectedRewardsScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### comp7.gui.shared.event_dispatcher.showComp7ShopPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### comp7.gui.shared.event_dispatcher.showComp7StylePreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, style, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Events and Handlers

### comp7.gui.shared.event_dispatcher.showComp7TokensRewardsScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### comp7.gui.shared.event_dispatcher.showComp7VehicleBanWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### comp7.gui.shared.event_dispatcher.showComp7VehiclePreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Vehicles

### comp7.gui.shared.event_dispatcher.showComp7WCIScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.showComp7WeeklyQuestsRewardsSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.shared.event_dispatcher.showComp7WhatsNewScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### comp7.gui.shared.event_dispatcher.showComp7YearlyRewardsScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### comp7.gui.shared.event_dispatcher.showComp7YearlyRewardsSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### comp7.gui.shared.event_dispatcher.showOlsInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.showOlsOfferGiftsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Store and Purchases

### comp7.gui.shared.event_dispatcher.showTournamentInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (infoPageKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### comp7.gui.shared.event_dispatcher.showWciInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- comp7.gui.shared.event_dispatcher.OptionalBlocks - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.shared.event_dispatcher.Window - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.load (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._cFocusChanged (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.layer (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._cInit (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.uniqueID (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._Window__attachToDecorator (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.show (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.tryFocus (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.typeFlag (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._cFini (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._onReady (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._swapShowingStates (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._getDecoratorViewModel (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.showingStatus (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._cPositionChanged (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.setParent (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.resetLayer (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._onContentReady (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._cReady (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._onHidden (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.windowFlags (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._Window__detachFromDecorator (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.content (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._Window__detachFromContent (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.isReady (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._onShown (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.destroy (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.size (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.isHidden (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._onContentReleased (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._Window__onContentStatusChanged (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._cResized (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._finalize (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._onDecoratorReady (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.parent (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._onFocus (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._Window__attachToContent (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._onDecoratorReleased (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.hide (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.canBeClosed (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.checkWindowFlags (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.decorator (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.setContent (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._cWindowStatusChanged (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.globalPosition (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.setDecorator (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.isModal (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._initialize (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.setLayer (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.reload (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.isFocused (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.stateFlag (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.modalityFlag (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.position (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window.getName (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.Window.windowStatus (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.Window._cShowingStatusChanged (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IIngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IIngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IIngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IIngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IIngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IIngameTournamentController.openOfferGifts (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IIngameTournamentController.getTournamentState (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IIngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IIngameTournamentController.openShop (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IIngameTournamentController.getNextShowmatch (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IIngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IIngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.MetaRootViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.MetaRootViews - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.MetaRootViews._member_type_ (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.shared.event_dispatcher.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> comp7.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- comp7.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- comp7.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)