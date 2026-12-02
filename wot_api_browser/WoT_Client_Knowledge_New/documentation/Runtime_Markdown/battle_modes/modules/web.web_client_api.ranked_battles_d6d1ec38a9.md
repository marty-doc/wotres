# web.web_client_api.ranked_battles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/web.web_client_api.ranked_battles
- **Objects:** 234
- **Updated:** 2026-12-02 11:23:43

## Objects

### web.web_client_api.ranked_battles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ranked_battles/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "BROWSER_BRIDGE_EVENT", 
    "BrowsersBridgeW2C", 
    "ClansWebApi", 
    "CloseWindowWebApi", 
    "ContextMenuWebApi", 
    "DEFAULT_WEB_HANDLERS", 
    "EVENT_BUS_SCOPE", 
    "Field", 
    "HangarSoundWebApi", 
    "IEventsCache", 
    "IItemsCache", 
    "IRankedBattlesController", 
    "NotificationWebApi", 
    "OpenRankedPagesMixin", 
    "OpenTabWebApi", 
    "OpenWindowWebApi", 
    "PersonalExchangeRatesDiscountsWebApi", 
    "QuestsWebApi", 
    "RANKEDBATTLES_CONSTS", 
    "RankedBattlesWebApi", 
    "RankedDossierKeys", 
    "RequestWebApi", 
    "SFViewLoadParams", 
    "SeasonResultTokenPatterns", 
    "ShopWebApi", 
    "SoundStateWebApi", 
    "SoundWebApi", 
    "UtilWebApi", 
    "VIEW_ALIAS", 
    "W2CSchema", 
    "_OpenTabWebApi", 
    "_ProxyDataSchema", 
    "_SoundStateWebApi", 
    "_packQuest", 
    "absolute_import", 
    "createRankedBattlesWebHandlers", 
    "createRankedOverlayHandlers", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "isRankedPlatform", 
    "partial", 
    "w2c", 
    "w2capi", 
    "webApiCollection"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.BROWSER_BRIDGE_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

browser_bridge_event

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.BrowsersBridgeW2C

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getHandlers", 
    "sendData", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.BrowsersBridgeW2C.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.BrowsersBridgeW2C"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.BrowsersBridgeW2C.sendData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.BrowsersBridgeW2C"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.ClansWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ClansWebApi__notificationCtrl", 
    "_ClansWebApi__webCtrl", 
    "friendsStatus", 
    "getClanInfo", 
    "getHandlers", 
    "getNewsCounters", 
    "membersOnline", 
    "membersStatus", 
    "setNewsCounter", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.ClansWebApi.friendsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.ClansWebApi.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.ClansWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.ClansWebApi.getNewsCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Clans and Team Play, Client-Server Communication

### web.web_client_api.ranked_battles.ClansWebApi.membersOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.ClansWebApi.membersStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.ClansWebApi.setNewsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Clans and Team Play, Client-Server Communication

### web.web_client_api.ranked_battles.CloseWindowWebApi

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.ranked_battles.CloseWindowWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.CloseWindowWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.ContextMenuWebApi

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### web.web_client_api.ranked_battles.ContextMenuWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.ContextMenuWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.Field"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.Field"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.HangarSoundWebApi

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

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.HangarSoundWebApi._hangarSoundFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.HangarSoundWebApi"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.HangarSoundWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.HangarSoundWebApi"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.HangarSoundWebApi.hangarSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.HangarSoundWebApi"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.IItemsCache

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.ranked_battles.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### web.web_client_api.ranked_battles.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Entities and Components

### web.web_client_api.ranked_battles.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### web.web_client_api.ranked_battles.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.ranked_battles.NotificationWebApi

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Social Features and Communication

### web.web_client_api.ranked_battles.NotificationWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.NotificationWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.OpenRankedPagesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenRankedPagesMixin__rankedController", 
    "openRankedOverlay", 
    "openRankedPage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.OpenRankedPagesMixin.openRankedOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.OpenRankedPagesMixin"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.OpenRankedPagesMixin.openRankedPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.OpenRankedPagesMixin"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.OpenTabWebApi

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.OpenTabWebApi.addTabIdCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tabId, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.OpenTabWebApi"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.OpenTabWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.OpenTabWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.OpenTabWebApi.last_stand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.OpenTabWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.OpenTabWebApi.open_bundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.OpenTabWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Store and Purchases

### web.web_client_api.ranked_battles.OpenTabWebApi.resource_well

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.OpenTabWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### web.web_client_api.ranked_battles.OpenWindowWebApi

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.ranked_battles.OpenWindowWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.OpenWindowWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.QuestsWebApi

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ranked_battles.QuestsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.QuestsWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.QuestsWebApi.handleGetQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.QuestsWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ranked_battles.QuestsWebApi.handleGetQuestsOld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.QuestsWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ranked_battles.QuestsWebApi.handleGetStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.QuestsWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ranked_battles.QuestsWebApi.handleGetTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.QuestsWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ranked_battles.QuestsWebApi.requestQuestDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ranked_battles.RANKEDBATTLES_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "INTRO_STATE_BEFORE_SEASON", 
    "INTRO_STATE_DISABLED", 
    "INTRO_STATE_NORMAL", 
    "RANKED_BATTLES_INFO_ID", 
    "RANKED_BATTLES_RANKS_ID", 
    "RANKED_BATTLES_RATING_ID", 
    "RANKED_BATTLES_REWARDS_ID", 
    "RANKED_BATTLES_REWARDS_LEAGUES_ID", 
    "RANKED_BATTLES_REWARDS_RANKEDS_ID", 
    "RANKED_BATTLES_REWARDS_YEAR_ID", 
    "RANKED_BATTLES_SHOP_ID", 
    "RANKED_BATTLES_YEAR_RATING_ID", 
    "RANKED_REWARDS_RANK_CURRENT", 
    "RANKED_REWARDS_RANK_LOCKED", 
    "RANKED_REWARDS_RANK_NEXT", 
    "RANKED_REWARDS_RANK_RECEIVED", 
    "RANKED_REWARDS_REWARDS_COUNT_4", 
    "RANKED_REWARDS_REWARDS_COUNT_5", 
    "RANKED_REWARDS_REWARDS_COUNT_7", 
    "RANKED_REWARDS_REWARD_SIZE_BIG", 
    "RANKED_REWARDS_REWARD_SIZE_SMALL", 
    "RANKED_REWARDS_YEAR_BIG", 
    "RANKED_REWARDS_YEAR_LARGE", 
    "RANKED_REWARDS_YEAR_MAIN_AVAILABLE_FOR", 
    "RANKED_REWARDS_YEAR_MEDIUM", 
    "RANKED_REWARDS_YEAR_SMALL", 
    "STATUS_ID_CURRENT", 
    "STATUS_ID_DONE", 
    "STATUS_ID_LOCK", 
    "WIDGET_MEDIUM_WIDTH", 
    "WIDGET_SMALL_WIDTH", 
    "YEAR_REWARD_SELECTED_STATUSES", 
    "YEAR_REWARD_STATUS_CURRENT", 
    "YEAR_REWARD_STATUS_CURRENT_CHOOSE", 
    "YEAR_REWARD_STATUS_CURRENT_FINAL", 
    "YEAR_REWARD_STATUS_LOCKED", 
    "YEAR_REWARD_STATUS_LOCKED_FINAL", 
    "YEAR_REWARD_STATUS_PASSED", 
    "YEAR_REWARD_STATUS_PASSED_FINAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.RankedBattlesWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_RankedBattlesWebApi__eventsCache", 
    "_RankedBattlesWebApi__getRankedSeasonDossier", 
    "_RankedBattlesWebApi__itemsCache", 
    "_RankedBattlesWebApi__rankedController", 
    "closeBrowser", 
    "getGamemodeState", 
    "getHandlers", 
    "getPlatformQuestsInfo", 
    "getSeasonsStats", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.ranked.OpenRankedPagesMixin"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.RankedBattlesWebApi._RankedBattlesWebApi__getRankedSeasonDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonKey, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.RankedBattlesWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.RankedBattlesWebApi.closeBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.RankedBattlesWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.RankedBattlesWebApi.getGamemodeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.RankedBattlesWebApi"
}

### web.web_client_api.ranked_battles.RankedBattlesWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.RankedBattlesWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.RankedBattlesWebApi.getPlatformQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.RankedBattlesWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ranked_battles.RankedBattlesWebApi.getSeasonsStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.RankedBattlesWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.RankedDossierKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ARCHIVE", 
    "SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.RequestWebApi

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

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ranked_battles.RequestWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.RequestWebApi"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.SFViewLoadParams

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.ranked_battles.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.SFViewLoadParams"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.ranked_battles.SeasonResultTokenPatterns

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "RANKED_OFF_BANNED", 
    "RANKED_OFF_BRONZE_LEAGUE_TOKEN", 
    "RANKED_OFF_GOLD_LEAGUE_TOKEN", 
    "RANKED_OFF_ROLLED", 
    "RANKED_OFF_SILVER_LEAGUE_TOKEN", 
    "RANKED_OFF_SPRINTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.ShopWebApi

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Store and Purchases

### web.web_client_api.ranked_battles.ShopWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.ShopWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.SoundStateWebApi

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

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.SoundStateWebApi._soundStateFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.SoundStateWebApi"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.SoundStateWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.SoundStateWebApi"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.SoundStateWebApi.setSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.SoundStateWebApi"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.SoundWebApi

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

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.SoundWebApi._soundFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.SoundWebApi"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.SoundWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.SoundWebApi"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.SoundWebApi.sound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.SoundWebApi"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.UtilWebApi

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.UtilWebApi._utilFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.UtilWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.UtilWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles.UtilWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.VIEW_ALIAS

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.ranked_battles.W2CSchema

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles._OpenTabWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenTabWebApi__getRankedShopCallback", 
    "_OpenTabWebApi__rankedController", 
    "_getVehiclePreviewReturnAlias", 
    "_getVehiclePreviewReturnCallback", 
    "_getVehicleStylePreviewCallback"
  ], 
  "bases": [
    "web.web_client_api.ui.OpenTabWebApi"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles._OpenTabWebApi._OpenTabWebApi__getRankedShopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles._OpenTabWebApi"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles._OpenTabWebApi._getVehiclePreviewReturnAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles._OpenTabWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.ranked_battles._OpenTabWebApi._getVehiclePreviewReturnCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles._OpenTabWebApi"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles._OpenTabWebApi._getVehicleStylePreviewCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ranked_battles._OpenTabWebApi"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Vehicle Customization, Equipment and Consumables

### web.web_client_api.ranked_battles._ProxyDataSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "data"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles._SoundStateWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_ON_EXIT_STATES"
  ], 
  "bases": [
    "web.web_client_api.sound.SoundStateWebApi"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles._packQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest, rankModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ranked_battles.createRankedBattlesWebHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.createRankedOverlayHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.ranked_battles.isRankedPlatform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Platform and System Integration

### web.web_client_api.ranked_battles.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.ranked_battles.webApiCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*apiProviders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

## Relationships

- web.web_client_api.ranked_battles.ShopWebApi - **INHERITS** -> web.web_client_api.shop.actions.ActionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi - **INHERITS** -> web.web_client_api.shop.stats.BalanceWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi - **INHERITS** -> web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi - **INHERITS** -> web.web_client_api.shop.trade.TradeWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi - **INHERITS** -> web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi - **INHERITS** -> web.web_client_api.shop.boosters.BoostersInfoWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi - **INHERITS** -> web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi - **INHERITS** -> web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi - **INHERITS** -> web.web_client_api.shop.common.SettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.ShopWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.ClansWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.ClansWebApi.membersOnline (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.ClansWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.ClansWebApi.membersStatus (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.ClansWebApi.friendsStatus (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.ClansWebApi.setNewsCounter (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.ClansWebApi.getNewsCounters (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.ClansWebApi.getClanInfo (Runtime class dictionary)
- web.web_client_api.ranked_battles.SoundWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.SoundWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.SoundWebApi.sound (Runtime class dictionary)
- web.web_client_api.ranked_battles.SoundWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.SoundWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.SoundWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.SoundWebApi._soundFini (Runtime class dictionary)
- web.web_client_api.ranked_battles.RankedDossierKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ranked_battles.QuestsWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ranked_battles.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.QuestsWebApi.handleGetQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.QuestsWebApi.requestQuestDescr (Runtime class dictionary)
- web.web_client_api.ranked_battles.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.QuestsWebApi.handleGetQuestsOld (Runtime class dictionary)
- web.web_client_api.ranked_battles.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.QuestsWebApi.handleGetTokens (Runtime class dictionary)
- web.web_client_api.ranked_battles.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.QuestsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.QuestsWebApi.handleGetStep (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.clan.ClanWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.profile.ProfileWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleSellWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.hangar.HangarWindowsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.boosters.BoostersWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.manual.ManualPageWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.chat.ChatWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.squad.SquadWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.premium.PremiumViewsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.tankman.OpenTankmanWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.dialogs.DialogsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.ranked.OpenRankedPagesMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **INHERITS** -> web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.OpenWindowWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.ranked_battles.IEventsCache.dailyQuests (Runtime property descriptor)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getGroups (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.ranked_battles.IEventsCache.prefetcher (Runtime property descriptor)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.fini (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getActiveQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getAllQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.ranked_battles.IEventsCache.questsProgress (Runtime property descriptor)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getCompensation (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getBattleQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.ranked_battles.IEventsCache.isStarted (Runtime property descriptor)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getCurrentEvents (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.start (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getPremiumQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getMotiveQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getDailyQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.ranked_battles.IEventsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.stop (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getActionEntities (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getRankedQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.init (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getAllEvents (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.clear (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getHiddenQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getQuestByID (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getAffectedAction (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getProgressiveReward (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getRentAction (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getEvents (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getEconomicsAction (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getActions (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.update (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getPersonalMissions (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getItemAction (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getBoosterAction (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IEventsCache.getFutureEvents (Runtime class dictionary)
- web.web_client_api.ranked_battles.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- web.web_client_api.ranked_battles.SFViewLoadParams - **DECLARES_PROPERTY** -> web.web_client_api.ranked_battles.SFViewLoadParams.uiImpl (Runtime property descriptor)
- web.web_client_api.ranked_battles.HangarSoundWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.HangarSoundWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.HangarSoundWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.HangarSoundWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.HangarSoundWebApi._hangarSoundFini (Runtime class dictionary)
- web.web_client_api.ranked_battles.HangarSoundWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.HangarSoundWebApi.hangarSound (Runtime class dictionary)
- web.web_client_api.ranked_battles.RequestWebApi - **INHERITS** -> web.web_client_api.request.access_token.AccessTokenWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RequestWebApi - **INHERITS** -> web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RequestWebApi - **INHERITS** -> web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RequestWebApi - **INHERITS** -> web.web_client_api.request.settings.SettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RequestWebApi - **INHERITS** -> web.web_client_api.request.spa_id.SpaIdWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RequestWebApi - **INHERITS** -> web.web_client_api.request.wgni_token.WgniTokenWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RequestWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.RequestWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenRankedPagesMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenRankedPagesMixin - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.OpenRankedPagesMixin.openRankedPage (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenRankedPagesMixin - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.OpenRankedPagesMixin.openRankedOverlay (Runtime class dictionary)
- web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange (Runtime class dictionary)
- web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts (Runtime class dictionary)
- web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange (Runtime class dictionary)
- web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict (Runtime class dictionary)
- web.web_client_api.ranked_battles.RANKEDBATTLES_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.BrowsersBridgeW2C - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.BrowsersBridgeW2C - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.BrowsersBridgeW2C.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.BrowsersBridgeW2C - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.BrowsersBridgeW2C.sendData (Runtime class dictionary)
- web.web_client_api.ranked_battles.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ranked_battles._SoundStateWebApi - **INHERITS** -> web.web_client_api.sound.SoundStateWebApi (Runtime class __bases__)
- web.web_client_api.ranked_battles.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ranked_battles.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getClientShields (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getCompensation (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.isEnabled (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.isYearGap (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getDivisions (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getClientRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.runQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.isUnset (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getDivision (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles.UtilWebApi - **INHERITS** -> web.web_client_api.ui.util.UtilWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.UtilWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.UtilWebApi - **INHERITS** -> web.web_client_api.ui.waiting.WaitingWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.UtilWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.UtilWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.UtilWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.UtilWebApi._utilFini (Runtime class dictionary)
- web.web_client_api.ranked_battles.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.ranked_battles.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ranked_battles.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.ranked_battles.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ranked_battles.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.ranked_battles.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ranked_battles.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.ranked_battles.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.ranked_battles.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.ranked_battles.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.ranked_battles.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.ranked_battles.NotificationWebApi - **INHERITS** -> web.web_client_api.ui.notification.NotificationWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.NotificationWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.NotificationWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.SoundStateWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.SoundStateWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.SoundStateWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.SoundStateWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.SoundStateWebApi._soundStateFini (Runtime class dictionary)
- web.web_client_api.ranked_battles.SoundStateWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.SoundStateWebApi.setSoundState (Runtime class dictionary)
- web.web_client_api.ranked_battles.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- web.web_client_api.ranked_battles.RankedBattlesWebApi - **INHERITS** -> web.web_client_api.ui.ranked.OpenRankedPagesMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RankedBattlesWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.RankedBattlesWebApi.getGamemodeState (Runtime class dictionary)
- web.web_client_api.ranked_battles.RankedBattlesWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.RankedBattlesWebApi.getPlatformQuestsInfo (Runtime class dictionary)
- web.web_client_api.ranked_battles.RankedBattlesWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.RankedBattlesWebApi.getSeasonsStats (Runtime class dictionary)
- web.web_client_api.ranked_battles.RankedBattlesWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.RankedBattlesWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.RankedBattlesWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.RankedBattlesWebApi.closeBrowser (Runtime class dictionary)
- web.web_client_api.ranked_battles.RankedBattlesWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.RankedBattlesWebApi._RankedBattlesWebApi__getRankedSeasonDossier (Runtime class dictionary)
- web.web_client_api.ranked_battles._OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.OpenTabWebApi (Runtime class __bases__)
- web.web_client_api.ranked_battles._OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles._OpenTabWebApi._getVehiclePreviewReturnAlias (Runtime class dictionary)
- web.web_client_api.ranked_battles._OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles._OpenTabWebApi._getVehicleStylePreviewCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles._OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles._OpenTabWebApi._getVehiclePreviewReturnCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles._OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles._OpenTabWebApi._OpenTabWebApi__getRankedShopCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.hangar.HangarTabWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.profile.ProfileTabWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.techtree.TechTreeTabWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.MissionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.barracks.BarracksWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.storage.StorageWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.strongholds.StrongholdsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.PersonalMissionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.badges.BadgesWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.frontline.OpenFrontLinePagesMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.referral.ReferralProgramPagesMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.maps_training.OpenMapsTrainingMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **INHERITS** -> web.web_client_api.battle_pass.BattlePassWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.OpenTabWebApi.addTabIdCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.OpenTabWebApi.last_stand (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.OpenTabWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.OpenTabWebApi.resource_well (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenTabWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.OpenTabWebApi.open_bundle (Runtime class dictionary)
- web.web_client_api.ranked_battles.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.Field - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.Field.hasType (Runtime class dictionary)
- web.web_client_api.ranked_battles.Field - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ranked_battles - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- web.web_client_api.ranked_battles - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.ranked_battles.ContextMenuWebApi - **INHERITS** -> web.web_client_api.ui.menu.UserMenuWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ContextMenuWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.ContextMenuWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles._ProxyDataSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ranked_battles.SeasonResultTokenPatterns - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ranked_battles.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.CloseWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.CloseWindowWebApi - **DECLARES_METHOD** -> web.web_client_api.ranked_battles.CloseWindowWebApi.getHandlers (Runtime class dictionary)