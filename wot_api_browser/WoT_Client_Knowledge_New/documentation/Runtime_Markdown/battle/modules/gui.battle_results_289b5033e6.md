# gui.battle_results

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results
- **Objects:** 69
- **Updated:** 2026-12-02 11:04:26

## Objects

### gui.battle_results

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BattleResultsService", 
    "EMBLEM_TYPE", 
    "IBattleResultsService", 
    "RequestEmblemContext", 
    "RequestResultsContext", 
    "components", 
    "composer", 
    "context", 
    "emblems", 
    "getBattleResultsServiceConfig", 
    "pbs_helpers", 
    "presenters", 
    "progress", 
    "random_stats_ctrl", 
    "reusable", 
    "service", 
    "settings", 
    "stats_ctrl", 
    "stored_sorting", 
    "templates", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "_BattleResultsService__appliedAddXPBonus", 
    "_BattleResultsService__battleResults", 
    "_BattleResultsService__buy", 
    "_BattleResultsService__eventsManager", 
    "_BattleResultsService__getAdditionalXPBattles", 
    "_BattleResultsService__handleLobbyViewLoaded", 
    "_BattleResultsService__makePremiumState", 
    "_BattleResultsService__notifyBattleResultsPosted", 
    "_BattleResultsService__onAddXPBonusChanged", 
    "_BattleResultsService__onPremiumBought", 
    "_BattleResultsService__onViewLoaded", 
    "_BattleResultsService__playerSatisfactionRatings", 
    "_BattleResultsService__postStatistics", 
    "_BattleResultsService__showResults", 
    "_BattleResultsService__statsCtrls", 
    "_BattleResultsService__updateReusableInfo", 
    "_BattleResultsService__updateStatsCtrl", 
    "appLoader", 
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "battleMatters", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "itemsCache", 
    "lobbyContext", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "resetPlayerSatisfactionRatings", 
    "saveStatsSorting", 
    "sessionProvider", 
    "submitPlayerSatisfactionRating", 
    "waitForBattleResults", 
    "wotPlusController"
  ], 
  "bases": [
    "skeletons.gui.battle_results.IBattleResultsService"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService._BattleResultsService__getAdditionalXPBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService._BattleResultsService__handleLobbyViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_results.BattleResultsService._BattleResultsService__makePremiumState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.BattleResultsService._BattleResultsService__notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.BattleResultsService._BattleResultsService__onAddXPBonusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService._BattleResultsService__onPremiumBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.BattleResultsService._BattleResultsService__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_results.BattleResultsService._BattleResultsService__postStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reusableInfo, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService._BattleResultsService__showResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService._BattleResultsService__updateReusableInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService._BattleResultsService__updateStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.BattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.BattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.BattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.BattleResultsService.resetPlayerSatisfactionRatings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.BattleResultsService.waitForBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.BattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.EMBLEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CLAN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.RequestEmblemContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_RequestEmblemContext__emblemType", 
    "_RequestEmblemContext__formationDBID", 
    "_RequestEmblemContext__textureID", 
    "getEmblemType", 
    "getFormationDBID", 
    "getTextureID", 
    "getUniqueID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.RequestEmblemContext.getEmblemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.RequestEmblemContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.RequestEmblemContext.getFormationDBID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.RequestEmblemContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.RequestEmblemContext.getTextureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.RequestEmblemContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.RequestEmblemContext.getUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.RequestEmblemContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.RequestResultsContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_RequestResultsContext__arenaBonusType", 
    "_RequestResultsContext__arenaUniqueID", 
    "_RequestResultsContext__resetCache", 
    "_RequestResultsContext__showIfPosted", 
    "_RequestResultsContext__showImmediately", 
    "getArenaBonusType", 
    "getArenaUniqueID", 
    "needToShowIfPosted", 
    "needToShowImmediately", 
    "resetCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.RequestResultsContext.getArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.RequestResultsContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.RequestResultsContext.getArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.RequestResultsContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.RequestResultsContext.needToShowIfPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.RequestResultsContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.RequestResultsContext.needToShowImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.RequestResultsContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.RequestResultsContext.resetCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.RequestResultsContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.getBattleResultsServiceConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.battle_results - **IMPORTS** -> gui.battle_results.templates (Runtime module namespace reference)
- gui.battle_results - **IMPORTS** -> gui.battle_results.context (Runtime module namespace reference)
- gui.battle_results - **IMPORTS** -> gui.battle_results.random_stats_ctrl (Runtime module namespace reference)
- gui.battle_results.RequestEmblemContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.RequestEmblemContext - **DECLARES_METHOD** -> gui.battle_results.RequestEmblemContext.getUniqueID (Runtime class dictionary)
- gui.battle_results.RequestEmblemContext - **DECLARES_METHOD** -> gui.battle_results.RequestEmblemContext.getTextureID (Runtime class dictionary)
- gui.battle_results.RequestEmblemContext - **DECLARES_METHOD** -> gui.battle_results.RequestEmblemContext.getEmblemType (Runtime class dictionary)
- gui.battle_results.RequestEmblemContext - **DECLARES_METHOD** -> gui.battle_results.RequestEmblemContext.getFormationDBID (Runtime class dictionary)
- gui.battle_results - **IMPORTS** -> gui.battle_results.stored_sorting (Runtime module namespace reference)
- gui.battle_results.RequestResultsContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.RequestResultsContext - **DECLARES_METHOD** -> gui.battle_results.RequestResultsContext.needToShowImmediately (Runtime class dictionary)
- gui.battle_results.RequestResultsContext - **DECLARES_METHOD** -> gui.battle_results.RequestResultsContext.resetCache (Runtime class dictionary)
- gui.battle_results.RequestResultsContext - **DECLARES_METHOD** -> gui.battle_results.RequestResultsContext.getArenaUniqueID (Runtime class dictionary)
- gui.battle_results.RequestResultsContext - **DECLARES_METHOD** -> gui.battle_results.RequestResultsContext.getArenaBonusType (Runtime class dictionary)
- gui.battle_results.RequestResultsContext - **DECLARES_METHOD** -> gui.battle_results.RequestResultsContext.needToShowIfPosted (Runtime class dictionary)
- gui.battle_results - **IMPORTS** -> gui.battle_results.composer (Runtime module namespace reference)
- gui.battle_results.EMBLEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results - **IMPORTS** -> gui.battle_results.stats_ctrl (Runtime module namespace reference)
- gui.battle_results.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.init (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **INHERITS** -> skeletons.gui.battle_results.IBattleResultsService (Runtime class __bases__)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.waitForBattleResults (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService._BattleResultsService__postStatistics (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService._BattleResultsService__onPremiumBought (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService._BattleResultsService__handleLobbyViewLoaded (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService._BattleResultsService__notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService._BattleResultsService__updateStatsCtrl (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService._BattleResultsService__onAddXPBonusChanged (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.init (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.resetPlayerSatisfactionRatings (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService._BattleResultsService__showResults (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService._BattleResultsService__onViewLoaded (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService._BattleResultsService__getAdditionalXPBattles (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService._BattleResultsService__makePremiumState (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService._BattleResultsService__updateReusableInfo (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.BattleResultsService - **DECLARES_METHOD** -> gui.battle_results.BattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results - **IMPORTS** -> gui.battle_results.service (Runtime module namespace reference)
- gui.battle_results - **IMPORTS** -> gui.battle_results.settings (Runtime module namespace reference)
- gui.battle_results - **IMPORTS** -> gui.battle_results.pbs_helpers (Runtime module namespace reference)
- gui.battle_results - **IMPORTS** -> gui.battle_results.emblems (Runtime module namespace reference)
- gui.battle_results - **IMPORTS** -> gui.battle_results.components (Runtime module namespace reference)
- gui.battle_results - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results - **IMPORTS** -> gui.battle_results.progress (Runtime module namespace reference)
- gui.battle_results - **IMPORTS** -> gui.battle_results.reusable (Runtime module namespace reference)
- gui.battle_results - **IMPORTS** -> gui.battle_results.presenters (Runtime module namespace reference)