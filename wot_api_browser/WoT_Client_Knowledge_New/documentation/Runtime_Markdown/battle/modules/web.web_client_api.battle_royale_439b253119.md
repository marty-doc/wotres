# web.web_client_api.battle_royale

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/web.web_client_api.battle_royale
- **Objects:** 127
- **Updated:** 2026-12-02 11:23:41

## Objects

### web.web_client_api.battle_royale

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/battle_royale/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BattleRoyaleSeasonAchievements", 
    "BattleRoyaleWebApi", 
    "CloseWindowWebApi", 
    "ContextMenuWebApi", 
    "FrontLineWebApi", 
    "HangarSoundWebApi", 
    "IBattleRoyaleController", 
    "IItemsCache", 
    "NotificationWebApi", 
    "OpenTabWebApi", 
    "OpenWindowWebApi", 
    "PersonalExchangeRatesDiscountsWebApi", 
    "QuestsWebApi", 
    "RequestWebApi", 
    "ShopWebApi", 
    "SoundStateWebApi", 
    "SoundWebApi", 
    "UtilWebApi", 
    "VehiclesWebApi", 
    "W2CSchema", 
    "absolute_import", 
    "createBattleRoyaleWebHanlders", 
    "dependency", 
    "listvalues", 
    "namedtuple", 
    "time_utils", 
    "w2c", 
    "w2capi", 
    "webApiCollection"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BattleRoyaleSeasonAchievements(season_id, episode_id, battle_count, kill_count, top1)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "battle_count", 
    "episode_id", 
    "kill_count", 
    "season_id", 
    "top1"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleRoyaleSeasonAchievements object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleRoyaleSeasonAchievements object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.battle_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.episode_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.kill_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.season_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.top1

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.BattleRoyaleWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleRoyaleWebApi__battleRoyale", 
    "_BattleRoyaleWebApi__getSeasonAchievements", 
    "_BattleRoyaleWebApi__getSeasons", 
    "_BattleRoyaleWebApi__itemsCache", 
    "_BattleRoyaleWebApi__validateSeasonData", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "getHandlers", 
    "getSeasonAchievements", 
    "handleGetCalendarInfo", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.BattleRoyaleWebApi._BattleRoyaleWebApi__getSeasonAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievements, template)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.BattleRoyaleWebApi._BattleRoyaleWebApi__getSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.BattleRoyaleWebApi._BattleRoyaleWebApi__validateSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### web.web_client_api.battle_royale.BattleRoyaleWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.battle_royale.BattleRoyaleWebApi.getSeasonAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.BattleRoyaleWebApi.handleGetCalendarInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.CloseWindowWebApi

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
    "web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.battle_royale.CloseWindowWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.CloseWindowWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### web.web_client_api.battle_royale.ContextMenuWebApi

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
    "web.web_client_api.ui.menu.UserMenuWebApiMixin"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### web.web_client_api.battle_royale.ContextMenuWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.ContextMenuWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### web.web_client_api.battle_royale.FrontLineWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FrontLineWebApi__epicController", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "getHandlers", 
    "handleGetCalendarInfo", 
    "handleGetPlayerDiscount", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.FrontLineWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.FrontLineWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.battle_royale.FrontLineWebApi.handleGetCalendarInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.FrontLineWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.FrontLineWebApi.handleGetPlayerDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.FrontLineWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.HangarSoundWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_hangarSoundFini", 
    "getHandlers", 
    "hangarSound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### web.web_client_api.battle_royale.HangarSoundWebApi._hangarSoundFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.HangarSoundWebApi"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### web.web_client_api.battle_royale.HangarSoundWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.HangarSoundWebApi"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.battle_royale.HangarSoundWebApi.hangarSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.HangarSoundWebApi"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### web.web_client_api.battle_royale.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.battle_royale.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Entities and Components, Vehicles

### web.web_client_api.battle_royale.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.battle_royale.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### web.web_client_api.battle_royale.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### web.web_client_api.battle_royale.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### web.web_client_api.battle_royale.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_royale.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### web.web_client_api.battle_royale.IItemsCache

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.battle_royale.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.NotificationWebApi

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
    "web.web_client_api.ui.notification.NotificationWebApiMixin"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### web.web_client_api.battle_royale.NotificationWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.NotificationWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### web.web_client_api.battle_royale.OpenTabWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addTabIdCallback", 
    "getHandlers", 
    "last_stand", 
    "open_bundle", 
    "resource_well", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.hangar.HangarTabWebApiMixin", 
    "web.web_client_api.ui.profile.ProfileTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin", 
    "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin", 
    "web.web_client_api.ui.missions.MissionsWebApiMixin", 
    "web.web_client_api.ui.barracks.BarracksWebApiMixin", 
    "web.web_client_api.ui.shop.ShopWebApiMixin", 
    "web.web_client_api.ui.storage.StorageWebApiMixin", 
    "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin", 
    "web.web_client_api.ui.missions.PersonalMissionsWebApiMixin", 
    "web.web_client_api.ui.badges.BadgesWebApiMixin", 
    "web.web_client_api.ui.frontline.OpenFrontLinePagesMixin", 
    "web.web_client_api.ui.referral.ReferralProgramPagesMixin", 
    "web.web_client_api.ui.maps_training.OpenMapsTrainingMixin", 
    "web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin", 
    "web.web_client_api.battle_pass.BattlePassWebApiMixin"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.OpenTabWebApi.addTabIdCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tabId, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.OpenTabWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.battle_royale.OpenTabWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.OpenTabWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.battle_royale.OpenTabWebApi.last_stand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.OpenTabWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.OpenTabWebApi.open_bundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.OpenTabWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### web.web_client_api.battle_royale.OpenTabWebApi.resource_well

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.OpenTabWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration

### web.web_client_api.battle_royale.OpenWindowWebApi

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.battle_royale.OpenWindowWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.OpenWindowWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EXCHNAGE_RATES_MAPPING", 
    "_PersonalExchangeRatesDiscountsWebApi__exchangeRatesProvider", 
    "_PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict", 
    "calculateCreditsToGoldExchange", 
    "calculateGoldToCreditsExchange", 
    "getHandlers", 
    "getPersonalDiscounts", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.QuestsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "_eventsCache", 
    "_marathonsCtrl", 
    "getHandlers", 
    "handleGetQuests", 
    "handleGetQuestsOld", 
    "handleGetStep", 
    "handleGetTokens", 
    "requestQuestDescr", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.battle_royale.QuestsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.battle_royale.QuestsWebApi.handleGetQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.battle_royale.QuestsWebApi.handleGetQuestsOld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.battle_royale.QuestsWebApi.handleGetStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.battle_royale.QuestsWebApi.handleGetTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.battle_royale.QuestsWebApi.requestQuestDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.battle_royale.RequestWebApi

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
    "web.web_client_api.request.access_token.AccessTokenWebApiMixin", 
    "web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin", 
    "web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin", 
    "web.web_client_api.request.settings.SettingsWebApiMixin", 
    "web.web_client_api.request.spa_id.SpaIdWebApiMixin", 
    "web.web_client_api.request.wgni_token.WgniTokenWebApiMixin"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.battle_royale.RequestWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.RequestWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.battle_royale.ShopWebApi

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
    "web.web_client_api.shop.actions.ActionsWebApiMixin", 
    "web.web_client_api.shop.stats.BalanceWebApiMixin", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin", 
    "web.web_client_api.shop.trade.TradeWebApiMixin", 
    "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
    "web.web_client_api.shop.boosters.BoostersInfoWebApiMixin", 
    "web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin", 
    "web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin", 
    "web.web_client_api.shop.common.SettingsWebApiMixin"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### web.web_client_api.battle_royale.ShopWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.ShopWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.battle_royale.SoundStateWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ON_EXIT_STATES", 
    "_soundStateFini", 
    "getHandlers", 
    "setSoundState", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.SoundStateWebApi._soundStateFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.SoundStateWebApi"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.SoundStateWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.SoundStateWebApi"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.battle_royale.SoundStateWebApi.setSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.SoundStateWebApi"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.SoundWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ENTER_EXIT_SOUND_MAPPING", 
    "_soundFini", 
    "getHandlers", 
    "sound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.SoundWebApi._soundFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.SoundWebApi"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.SoundWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.SoundWebApi"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.battle_royale.SoundWebApi.sound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.SoundWebApi"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.UtilWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_utilFini", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.util.UtilWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin", 
    "web.web_client_api.ui.waiting.WaitingWebApiMixin"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.UtilWebApi._utilFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.UtilWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.UtilWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.UtilWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.battle_royale.VehiclesWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_VehiclesWebApi__getAvgDamageShells", 
    "_VehiclesWebApi__getPiercingPowerShells", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "dismountVehicleEnhancement", 
    "getHandlers", 
    "itemsCache", 
    "setVehicleEnhancement", 
    "vehicleInfo", 
    "vehicleParams", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.battle_royale.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### web.web_client_api.battle_royale.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Equipment and Consumables, Penetration and Ricochets

### web.web_client_api.battle_royale.VehiclesWebApi.dismountVehicleEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.battle_royale.VehiclesWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### web.web_client_api.battle_royale.VehiclesWebApi.setVehicleEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.battle_royale.VehiclesWebApi.vehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi"
}

**Additional Topics:** Vehicles, Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.VehiclesWebApi.vehicleParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.battle_royale.W2CSchema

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.createBattleRoyaleWebHanlders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_royale.webApiCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*apiProviders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- web.web_client_api.battle_royale.ShopWebApi - **INHERITS** -> web.web_client_api.shop.actions.ActionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi - **INHERITS** -> web.web_client_api.shop.stats.BalanceWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi - **INHERITS** -> web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi - **INHERITS** -> web.web_client_api.shop.trade.TradeWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi - **INHERITS** -> web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi - **INHERITS** -> web.web_client_api.shop.boosters.BoostersInfoWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi - **INHERITS** -> web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi - **INHERITS** -> web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi - **INHERITS** -> web.web_client_api.shop.common.SettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.ShopWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements - **DECLARES_METHOD** -> web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements._make (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements - **DECLARES_PROPERTY** -> web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.top1 (Runtime property descriptor)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements - **DECLARES_PROPERTY** -> web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.episode_id (Runtime property descriptor)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements - **DECLARES_PROPERTY** -> web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.season_id (Runtime property descriptor)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements - **DECLARES_METHOD** -> web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements._replace (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements - **DECLARES_METHOD** -> web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements._asdict (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements - **DECLARES_PROPERTY** -> web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.kill_count (Runtime property descriptor)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements - **DECLARES_PROPERTY** -> web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.battle_count (Runtime property descriptor)
- web.web_client_api.battle_royale.VehiclesWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.battle_royale.VehiclesWebApi - **INHERITS** -> web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.VehiclesWebApi.dismountVehicleEnhancement (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.VehiclesWebApi.vehicleParams (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.VehiclesWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.VehiclesWebApi.setVehicleEnhancement (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.VehiclesWebApi.vehicleInfo (Runtime class dictionary)
- web.web_client_api.battle_royale.SoundWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_royale.SoundWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.SoundWebApi.sound (Runtime class dictionary)
- web.web_client_api.battle_royale.SoundWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.SoundWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.SoundWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.SoundWebApi._soundFini (Runtime class dictionary)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.hangar.HangarTabWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.profile.ProfileTabWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.techtree.TechTreeTabWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.MissionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.barracks.BarracksWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.storage.StorageWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.strongholds.StrongholdsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.PersonalMissionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.badges.BadgesWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.frontline.OpenFrontLinePagesMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.referral.ReferralProgramPagesMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.maps_training.OpenMapsTrainingMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **INHERITS** -> web.web_client_api.battle_pass.BattlePassWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.OpenTabWebApi.addTabIdCallback (Runtime class dictionary)
- web.web_client_api.battle_royale.OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.OpenTabWebApi.last_stand (Runtime class dictionary)
- web.web_client_api.battle_royale.OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.OpenTabWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.OpenTabWebApi.resource_well (Runtime class dictionary)
- web.web_client_api.battle_royale.OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.OpenTabWebApi.open_bundle (Runtime class dictionary)
- web.web_client_api.battle_royale.QuestsWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.battle_royale.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.QuestsWebApi.handleGetQuests (Runtime class dictionary)
- web.web_client_api.battle_royale.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.QuestsWebApi.requestQuestDescr (Runtime class dictionary)
- web.web_client_api.battle_royale.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.QuestsWebApi.handleGetQuestsOld (Runtime class dictionary)
- web.web_client_api.battle_royale.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.QuestsWebApi.handleGetTokens (Runtime class dictionary)
- web.web_client_api.battle_royale.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.QuestsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.QuestsWebApi.handleGetStep (Runtime class dictionary)
- web.web_client_api.battle_royale.UtilWebApi - **INHERITS** -> web.web_client_api.ui.util.UtilWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.UtilWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.UtilWebApi - **INHERITS** -> web.web_client_api.ui.waiting.WaitingWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.UtilWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.UtilWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.UtilWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.UtilWebApi._utilFini (Runtime class dictionary)
- web.web_client_api.battle_royale.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.battle_royale.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.battle_royale.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.battle_royale.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.battle_royale.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.battle_royale.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.battle_royale.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.battle_royale.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.battle_royale.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.battle_royale.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.battle_royale.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.battle_royale.NotificationWebApi - **INHERITS** -> web.web_client_api.ui.notification.NotificationWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.NotificationWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.NotificationWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.SoundStateWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_royale.SoundStateWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.SoundStateWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.SoundStateWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.SoundStateWebApi._soundStateFini (Runtime class dictionary)
- web.web_client_api.battle_royale.SoundStateWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.SoundStateWebApi.setSoundState (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.battle_royale.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.fightClick (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getQuests (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_PROPERTY** -> web.web_client_api.battle_royale.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getModeState (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.isActive (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController - **DECLARES_METHOD** -> web.web_client_api.battle_royale.IBattleRoyaleController.getStats (Runtime class dictionary)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.clan.ClanWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.profile.ProfileWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleSellWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.hangar.HangarWindowsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.boosters.BoostersWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.manual.ManualPageWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.chat.ChatWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.squad.SquadWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.premium.PremiumViewsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.tankman.OpenTankmanWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.dialogs.DialogsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.ranked.OpenRankedPagesMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **INHERITS** -> web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.OpenWindowWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.battle_royale.FrontLineWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.battle_royale.FrontLineWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.FrontLineWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.FrontLineWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.FrontLineWebApi.handleGetPlayerDiscount (Runtime class dictionary)
- web.web_client_api.battle_royale.FrontLineWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.FrontLineWebApi.handleGetCalendarInfo (Runtime class dictionary)
- web.web_client_api.battle_royale - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- web.web_client_api.battle_royale.HangarSoundWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_royale.HangarSoundWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.HangarSoundWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.HangarSoundWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.HangarSoundWebApi._hangarSoundFini (Runtime class dictionary)
- web.web_client_api.battle_royale.HangarSoundWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.HangarSoundWebApi.hangarSound (Runtime class dictionary)
- web.web_client_api.battle_royale.RequestWebApi - **INHERITS** -> web.web_client_api.request.access_token.AccessTokenWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.RequestWebApi - **INHERITS** -> web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.RequestWebApi - **INHERITS** -> web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.RequestWebApi - **INHERITS** -> web.web_client_api.request.settings.SettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.RequestWebApi - **INHERITS** -> web.web_client_api.request.spa_id.SpaIdWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.RequestWebApi - **INHERITS** -> web.web_client_api.request.wgni_token.WgniTokenWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.RequestWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.RequestWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.battle_royale.BattleRoyaleWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.battle_royale.BattleRoyaleWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.BattleRoyaleWebApi.getSeasonAchievements (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.BattleRoyaleWebApi._BattleRoyaleWebApi__validateSeasonData (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.BattleRoyaleWebApi._BattleRoyaleWebApi__getSeasonAchievements (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.BattleRoyaleWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.BattleRoyaleWebApi.handleGetCalendarInfo (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.BattleRoyaleWebApi._BattleRoyaleWebApi__getSeasons (Runtime class dictionary)
- web.web_client_api.battle_royale.ContextMenuWebApi - **INHERITS** -> web.web_client_api.ui.menu.UserMenuWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ContextMenuWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.ContextMenuWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange (Runtime class dictionary)
- web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts (Runtime class dictionary)
- web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange (Runtime class dictionary)
- web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict (Runtime class dictionary)
- web.web_client_api.battle_royale.CloseWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.CloseWindowWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_royale.CloseWindowWebApi.getHandlers (Runtime class dictionary)