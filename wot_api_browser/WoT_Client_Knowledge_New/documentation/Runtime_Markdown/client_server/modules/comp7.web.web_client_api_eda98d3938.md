# comp7.web.web_client_api

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/comp7.web.web_client_api
- **Objects:** 86
- **Updated:** 2026-12-02 10:58:29

## Objects

### comp7.web.web_client_api

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/web/web_client_api/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Comp7OpenWindowWebApi", 
    "Comp7WebApi", 
    "EVENT_BUS_SCOPE", 
    "IComp7Controller", 
    "IComp7ShopController", 
    "OpenComp7Mixin", 
    "OpenWindowWebApi", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "ui", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.Comp7OpenWindowWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.OpenWindowWebApi", 
    "comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.web.web_client_api.Comp7OpenWindowWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.Comp7OpenWindowWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.web.web_client_api.Comp7WebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7WebApi__comp7Controller", 
    "_Comp7WebApi__comp7ShopController", 
    "closeBrowser", 
    "getGamemodeState", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.Comp7WebApi.closeBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.Comp7WebApi"
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.Comp7WebApi.getGamemodeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.Comp7WebApi"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.web.web_client_api.Comp7WebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.Comp7WebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.web.web_client_api.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.web.web_client_api.IComp7Controller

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

### comp7.web.web_client_api.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.web.web_client_api.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.web.web_client_api.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### comp7.web.web_client_api.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.web.web_client_api.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.web.web_client_api.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.web.web_client_api.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.web.web_client_api.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.web.web_client_api.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.web.web_client_api.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.web.web_client_api.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.web.web_client_api.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.web.web_client_api.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.web.web_client_api.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.web.web_client_api.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.web.web_client_api.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Store and Purchases

### comp7.web.web_client_api.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.web.web_client_api.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.web.web_client_api.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### comp7.web.web_client_api.IComp7ShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "buyProduct", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "isShopEnabled", 
    "onDataUpdated", 
    "onShopStateChanged", 
    "validateCachedProducts"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.web.web_client_api.IComp7ShopController.buyProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7ShopController.getProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7ShopController.hasNewDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7ShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.web.web_client_api.IComp7ShopController.hasNewProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### comp7.web.web_client_api.IComp7ShopController.isShopEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.IComp7ShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.web.web_client_api.IComp7ShopController.validateCachedProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, Security and Validation

### comp7.web.web_client_api.OpenComp7Mixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "openComp7Page", 
    "setIsComp7BonsBannerVisited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.OpenComp7Mixin.openComp7Page

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.OpenComp7Mixin"
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.OpenComp7Mixin.setIsComp7BonsBannerVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.OpenComp7Mixin"
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.OpenWindowWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin", 
    "web.web_client_api.ui.clan.ClanWindowWebApiMixin", 
    "web.web_client_api.ui.profile.ProfileWindowWebApiMixin", 
    "web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleSellWebApiMixin", 
    "web.web_client_api.ui.hangar.HangarWindowsWebApiMixin", 
    "web.web_client_api.ui.boosters.BoostersWindowWebApiMixin", 
    "web.web_client_api.ui.manual.ManualPageWebApiMixin", 
    "web.web_client_api.ui.chat.ChatWebApiMixin", 
    "web.web_client_api.ui.squad.SquadWebApiMixin", 
    "web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin", 
    "web.web_client_api.ui.premium.PremiumViewsWebApiMixin", 
    "web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin", 
    "web.web_client_api.ui.tankman.OpenTankmanWebApiMixin", 
    "web.web_client_api.ui.dialogs.DialogsWebApiMixin", 
    "web.web_client_api.ui.ranked.OpenRankedPagesMixin", 
    "web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.web.web_client_api.OpenWindowWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.OpenWindowWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.web.web_client_api.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.web.web_client_api.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.web.web_client_api.SFViewLoadParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.web.web_client_api.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.web.web_client_api.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.clan.ClanWindowWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.profile.ProfileWindowWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleSellWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.hangar.HangarWindowsWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.boosters.BoostersWindowWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.manual.ManualPageWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.chat.ChatWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.squad.SquadWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.premium.PremiumViewsWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.tankman.OpenTankmanWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.dialogs.DialogsWebApiMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.ranked.OpenRankedPagesMixin (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **INHERITS** -> web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi (Runtime class __bases__)
- comp7.web.web_client_api.OpenWindowWebApi - **DECLARES_METHOD** -> comp7.web.web_client_api.OpenWindowWebApi.getHandlers (Runtime class dictionary)
- comp7.web.web_client_api.IComp7ShopController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.web.web_client_api.IComp7ShopController - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.web.web_client_api.IComp7ShopController - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7ShopController.buyProduct (Runtime class dictionary)
- comp7.web.web_client_api.IComp7ShopController - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.web.web_client_api.IComp7ShopController - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.web.web_client_api.IComp7ShopController - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7ShopController.getProducts (Runtime class dictionary)
- comp7.web.web_client_api.IComp7ShopController - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.web.web_client_api.OpenComp7Mixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.web.web_client_api.OpenComp7Mixin - **DECLARES_METHOD** -> comp7.web.web_client_api.OpenComp7Mixin.setIsComp7BonsBannerVisited (Runtime class dictionary)
- comp7.web.web_client_api.OpenComp7Mixin - **DECLARES_METHOD** -> comp7.web.web_client_api.OpenComp7Mixin.openComp7Page (Runtime class dictionary)
- comp7.web.web_client_api.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- comp7.web.web_client_api - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.web.web_client_api.Comp7OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.OpenWindowWebApi (Runtime class __bases__)
- comp7.web.web_client_api.Comp7OpenWindowWebApi - **INHERITS** -> comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin (Runtime class __bases__)
- comp7.web.web_client_api.Comp7OpenWindowWebApi - **DECLARES_METHOD** -> comp7.web.web_client_api.Comp7OpenWindowWebApi.getHandlers (Runtime class dictionary)
- comp7.web.web_client_api - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- comp7.web.web_client_api - **IMPORTS** -> comp7.web.web_client_api.ui (Runtime module namespace reference)
- comp7.web.web_client_api.Comp7WebApi - **INHERITS** -> comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin (Runtime class __bases__)
- comp7.web.web_client_api.Comp7WebApi - **DECLARES_METHOD** -> comp7.web.web_client_api.Comp7WebApi.getHandlers (Runtime class dictionary)
- comp7.web.web_client_api.Comp7WebApi - **DECLARES_METHOD** -> comp7.web.web_client_api.Comp7WebApi.closeBrowser (Runtime class dictionary)
- comp7.web.web_client_api.Comp7WebApi - **DECLARES_METHOD** -> comp7.web.web_client_api.Comp7WebApi.getGamemodeState (Runtime class dictionary)
- comp7.web.web_client_api.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.web.web_client_api.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- comp7.web.web_client_api.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.web.web_client_api.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.subModes (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.rating (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.bans (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.isElite (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.progression (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_METHOD** -> comp7.web.web_client_api.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.web.web_client_api.IComp7Controller - **DECLARES_PROPERTY** -> comp7.web.web_client_api.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.web.web_client_api.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- comp7.web.web_client_api.SFViewLoadParams - **DECLARES_PROPERTY** -> comp7.web.web_client_api.SFViewLoadParams.uiImpl (Runtime property descriptor)