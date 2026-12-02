# gui.wgcg.web_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.wgcg.web_controller
- **Objects:** 258
- **Updated:** 2026-12-02 11:18:01

## Objects

### gui.wgcg.web_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/web_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "BigWorld", 
    "CLAN_APPLICATION_STATES", 
    "CLAN_DOSSIER_LIFE_TIME", 
    "CLAN_INVITE_STATES", 
    "CONST_CONTAINER", 
    "CachedValue", 
    "ClanCache", 
    "ClanFavouriteAttributesCtx", 
    "ClanGlobalMapStatsCtx", 
    "ClanInfoCtx", 
    "ClanMembersCtx", 
    "ClanRatingsCtx", 
    "GetClanAppsCount", 
    "GetClanInvitesCount", 
    "GetProvincesCtx", 
    "HofUserExcludeCtx", 
    "HofUserInfoCtx", 
    "HofUserRestoreCtx", 
    "ILobbyContext", 
    "IWebController", 
    "MyClanAccountProfile", 
    "ReprInjector", 
    "ResponseCodes", 
    "SYNC_KEYS", 
    "StrongholdInfoCtx", 
    "StrongholdStatisticsCtx", 
    "SystemMessages", 
    "UndefinedState", 
    "UserCache", 
    "WGNC_DATA_PROXY_TYPE", 
    "WebController", 
    "WebListeners", 
    "WebRequestDataType", 
    "_CACHE_KEYS", 
    "_CLAN_WGNC_NOTIFICATION_TYPES", 
    "_ClanDossier", 
    "_logger", 
    "_showError", 
    "adisp_async", 
    "adisp_process", 
    "clan_formatters", 
    "defaultdict", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "g_wgncEvents", 
    "items", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CLAN_APPLICATION_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "ALL", 
    "DECLINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CLAN_DOSSIER_LIFE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3600

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CLAN_INVITE_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "ALL", 
    "DECLINED", 
    "DECLINED_RESENT", 
    "DELETED", 
    "ERROR", 
    "EXPIRED", 
    "EXPIRED_RESENT", 
    "PROCESSED", 
    "isActive"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### gui.wgcg.web_controller.CLAN_INVITE_STATES.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CLAN_INVITE_STATES"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### gui.wgcg.web_controller.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CachedValue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_now", 
    "get", 
    "getCachedValue", 
    "isExpired", 
    "set", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CachedValue._now

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CachedValue.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CachedValue.getCachedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CachedValue.isExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CachedValue.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.CachedValue.sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.CachedValue"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "KEYS", 
    "_getCache", 
    "_setCache", 
    "clear", 
    "get", 
    "set", 
    "write"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanCache.KEYS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanCache.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanCache.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanCache.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanFavouriteAttributesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getClanID", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, XML and Game Configuration

### gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getClanID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanFavouriteAttributesCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, XML and Game Configuration

### gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanFavouriteAttributesCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, XML and Game Configuration

### gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanFavouriteAttributesCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, XML and Game Configuration

### gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanFavouriteAttributesCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanGlobalMapStatsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanGlobalMapStatsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanGlobalMapStatsCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanGlobalMapStatsCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanGlobalMapStatsCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanGlobalMapStatsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanGlobalMapStatsCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanGlobalMapStatsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanGlobalMapStatsCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Security and Validation

### gui.wgcg.web_controller.ClanInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanInfoCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanInfoCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanInfoCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanInfoCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanInfoCtx.getFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanInfoCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanInfoCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanInfoCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanInfoCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Security and Validation

### gui.wgcg.web_controller.ClanInfoCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanInfoCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanMembersCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanMembersCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanMembersCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanMembersCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanMembersCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanMembersCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanMembersCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanRatingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getClanIDs", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanRatingsCtx.getClanIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanRatingsCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanRatingsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanRatingsCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanRatingsCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanRatingsCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ClanRatingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ClanRatingsCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.GetClanAppsCount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanApplicationsCtx"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.GetClanAppsCount.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.GetClanAppsCount"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.GetClanAppsCount.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.GetClanAppsCount"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Security and Validation

### gui.wgcg.web_controller.GetClanAppsCount.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.GetClanAppsCount"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.GetClanInvitesCount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanInvitesCtx"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### gui.wgcg.web_controller.GetClanInvitesCount.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.GetClanInvitesCount"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### gui.wgcg.web_controller.GetClanInvitesCount.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.GetClanInvitesCount"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Security and Validation

### gui.wgcg.web_controller.GetClanInvitesCount.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.GetClanInvitesCount"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### gui.wgcg.web_controller.GetProvincesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.GetProvincesCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.GetProvincesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.GetProvincesCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.GetProvincesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.GetProvincesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.GetProvincesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller.GetProvincesCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.GetProvincesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.wgcg.web_controller.HofUserExcludeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.hof.contexts._BaseHofRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.HofUserExcludeCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.HofUserExcludeCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller.HofUserInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.hof.contexts._BaseHofRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.HofUserInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.HofUserInfoCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller.HofUserRestoreCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.hof.contexts._BaseHofRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.wgcg.web_controller.HofUserRestoreCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.HofUserRestoreCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.web_controller.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.web_controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.wgcg.web_controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.web_controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.MyClanAccountProfile

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "itemsCache", 
    "resyncBwInfo"
  ], 
  "bases": [
    "gui.clans.clan_account_profile.ClanAccountProfile"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.MyClanAccountProfile.resyncBwInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.MyClanAccountProfile"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.ResponseCodes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.SYNC_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "APPS", 
    "CLAN_INFO", 
    "INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.StrongholdInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.StrongholdInfoCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.StrongholdInfoCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.StrongholdInfoCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.StrongholdInfoCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.StrongholdInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.StrongholdInfoCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.StrongholdStatisticsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.StrongholdStatisticsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.StrongholdStatisticsCtx"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.StrongholdStatisticsCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.StrongholdStatisticsCtx"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.StrongholdStatisticsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.StrongholdStatisticsCtx"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### gui.wgcg.web_controller.StrongholdStatisticsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.StrongholdStatisticsCtx"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.StrongholdStatisticsCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.StrongholdStatisticsCtx"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.UndefinedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getNextState"
  ], 
  "bases": [
    "gui.wgcg.states._State"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.UndefinedState._getNextState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.UndefinedState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.UserCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "requestUsers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.UserCache.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.UserCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller.WGNC_DATA_PROXY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BECOME_RECRUITER", 
    "CLAN_APP", 
    "CLAN_APP_ACCEPTED", 
    "CLAN_APP_ACCEPTED_FOR_MEMBERS", 
    "CLAN_APP_DECLINED", 
    "CLAN_APP_DECLINED_FOR_MEMBERS", 
    "CLAN_INVITE", 
    "CLAN_INVITES_CREATED", 
    "CLAN_INVITE_ACCEPTED", 
    "CLAN_INVITE_DECLINED", 
    "CLAN_SUPPLY_QUEST_UPDATE", 
    "INTEGRATED_AUCTION_RATE_BELOW_COMPETITIVE", 
    "INTEGRATED_AUCTION_RATE_ERROR", 
    "INTEGRATED_AUCTION_RATE_LOST", 
    "MAPBOX_EVENT_ENDED_NOTIFICATION", 
    "MAPBOX_EVENT_STARTED_NOTIFICATION", 
    "MAPBOX_REWARD_RECEIVED_NOTIFICATION", 
    "MAPBOX_SURVEY_AVAILABLE_NOTIFICATION", 
    "PAYMENT_METHOD_CHANGE_NOTIFICATION", 
    "SHOW_IN_BROWSER", 
    "SHOW_PROMO_TEASER", 
    "SHOW_REFERRAL_WINDOW", 
    "UNDEFINED", 
    "UPDATE_CLAN_NOTIFICATION", 
    "UPDATE_REFERRAL_BUBBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_WebController__cleanDossiers", 
    "_WebController__onClanEnableChanged", 
    "_WebController__onClanInfoChanged", 
    "_WebController__onServerSettingChanged", 
    "_onClanCacheRead", 
    "_onClanMembersListChanged", 
    "_onProxyDataItemShowByDefault", 
    "changeState", 
    "clearClanCommonDataCache", 
    "compareStates", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getClanInfo", 
    "getLimits", 
    "getRequesterConfig", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "lobbyContext", 
    "login", 
    "onStateUpdated", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "simEnableClan", 
    "simEnableWGCG", 
    "simWGCGEnabled", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "gui.wgcg.subscriptions.WebListeners", 
    "skeletons.gui.web.IWebController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController._WebController__cleanDossiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController._WebController__onClanEnableChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController._WebController__onClanInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController._WebController__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController._onClanCacheRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController._onClanMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController._onProxyDataItemShowByDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.compareStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.getRequesterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller.WebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller.WebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.wgcg.web_controller.WebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller.WebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller.WebController.simEnableClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.simEnableWGCG

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.simWGCGEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebListeners

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "addListener", 
    "getListenersIterator", 
    "notify"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.web_controller.WebListeners.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebListeners"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.web_controller.WebListeners.getListenersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebListeners"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.web_controller.WebListeners.notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.WebListeners"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.WebRequestDataType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 123, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.wgcg.web_controller._CACHE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "APPS", 
    "INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "_ClanDossier__applicationHandler", 
    "_ClanDossier__cantResync", 
    "_ClanDossier__changeWebInfo", 
    "_ClanDossier__clanAppNotificationHandler", 
    "_ClanDossier__clanApplicationHandler", 
    "_ClanDossier__clanInviteCreatedNotificationHandler", 
    "_ClanDossier__clanInviteNotificationHandler", 
    "_ClanDossier__clanInvitesHandler", 
    "_ClanDossier__clanMembersNotificationHandler", 
    "_ClanDossier__createInvitesHandler", 
    "_ClanDossier__doRequest", 
    "_ClanDossier__requestClanRatings", 
    "canAcceptsJoinRequests", 
    "canIHandleClanInvites", 
    "fini", 
    "getAppsCount", 
    "getClanInfo", 
    "getDbID", 
    "getInvitesCount", 
    "getLimits", 
    "hasClanApplication", 
    "hasFreePlaces", 
    "isClanInviteSent", 
    "isClanValid", 
    "isMyClan", 
    "isSynced", 
    "processClanCache", 
    "processClanMembersListChange", 
    "processRequestResponse", 
    "processWgncNotification", 
    "requestApplicationsCount", 
    "requestClanInfo", 
    "requestClanRatings", 
    "requestFavouriteAttributes", 
    "requestGlobalMapStats", 
    "requestHofUserExclude", 
    "requestHofUserInfo", 
    "requestHofUserRestore", 
    "requestInvitationsCount", 
    "requestMembers", 
    "requestProvinces", 
    "requestStrongholdInfo", 
    "requestStrongholdStatistics", 
    "resync", 
    "resyncAppsCount", 
    "resyncClanInfo", 
    "resyncInvitesCount", 
    "updateClanCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier._ClanDossier__applicationHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.web_controller._ClanDossier._ClanDossier__cantResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, force, waitForSync)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier._ClanDossier__changeWebInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, value, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier._ClanDossier__clanAppNotificationHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.web_controller._ClanDossier._ClanDossier__clanApplicationHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.web_controller._ClanDossier._ClanDossier__clanInviteCreatedNotificationHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables, Events and Handlers

### gui.wgcg.web_controller._ClanDossier._ClanDossier__clanInviteNotificationHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables, Events and Handlers

### gui.wgcg.web_controller._ClanDossier._ClanDossier__clanInvitesHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.web_controller._ClanDossier._ClanDossier__clanMembersNotificationHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.web_controller._ClanDossier._ClanDossier__createInvitesHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.web_controller._ClanDossier._ClanDossier__doRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier._ClanDossier__requestClanRatings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.canAcceptsJoinRequests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.canIHandleClanInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### gui.wgcg.web_controller._ClanDossier.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.getAppsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.getDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.getInvitesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### gui.wgcg.web_controller._ClanDossier.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.hasClanApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.hasFreePlaces

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.isClanInviteSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Social Features and Communication

### gui.wgcg.web_controller._ClanDossier.isClanValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.isMyClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.isSynced

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.processClanCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.wgcg.web_controller._ClanDossier.processClanMembersListChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.wgcg.web_controller._ClanDossier.processRequestResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Client-Server Communication, Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.processWgncNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Platform and System Integration

### gui.wgcg.web_controller._ClanDossier.requestApplicationsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.requestClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.requestClanRatings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.requestFavouriteAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.requestGlobalMapStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.requestHofUserExclude

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.requestHofUserInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.requestHofUserRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.requestInvitationsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.requestMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.requestProvinces

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.requestStrongholdInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.requestStrongholdStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### gui.wgcg.web_controller._ClanDossier.resync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.resyncAppsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.resyncClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.resyncInvitesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._ClanDossier.updateClanCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller._ClanDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.wgcg.web_controller._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.wgcg.web_controller._showError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result, ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.wgcg.web_controller.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.web_controller.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgcg.web_controller.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.web_controller.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.wgcg.web_controller.CachedValue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.CachedValue - **DECLARES_METHOD** -> gui.wgcg.web_controller.CachedValue.set (Runtime class dictionary)
- gui.wgcg.web_controller.CachedValue - **DECLARES_METHOD** -> gui.wgcg.web_controller.CachedValue.get (Runtime class dictionary)
- gui.wgcg.web_controller.CachedValue - **DECLARES_METHOD** -> gui.wgcg.web_controller.CachedValue.sync (Runtime class dictionary)
- gui.wgcg.web_controller.CachedValue - **DECLARES_METHOD** -> gui.wgcg.web_controller.CachedValue._now (Runtime class dictionary)
- gui.wgcg.web_controller.CachedValue - **DECLARES_METHOD** -> gui.wgcg.web_controller.CachedValue.getCachedValue (Runtime class dictionary)
- gui.wgcg.web_controller.CachedValue - **DECLARES_METHOD** -> gui.wgcg.web_controller.CachedValue.isExpired (Runtime class dictionary)
- gui.wgcg.web_controller.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.ReprInjector - **DECLARES_METHOD** -> gui.wgcg.web_controller.ReprInjector.simple (Runtime class dictionary)
- gui.wgcg.web_controller.ReprInjector - **DECLARES_METHOD** -> gui.wgcg.web_controller.ReprInjector.withParent (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdInfoCtx - **INHERITS** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.web_controller.StrongholdInfoCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.StrongholdInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdInfoCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.StrongholdInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdInfoCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.StrongholdInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.CLAN_INVITE_STATES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.web_controller.CLAN_INVITE_STATES - **DECLARES_METHOD** -> gui.wgcg.web_controller.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- gui.wgcg.web_controller.ClanGlobalMapStatsCtx - **INHERITS** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.web_controller.ClanGlobalMapStatsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanGlobalMapStatsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.ClanGlobalMapStatsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanGlobalMapStatsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.web_controller.ClanGlobalMapStatsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanGlobalMapStatsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanGlobalMapStatsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanGlobalMapStatsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanMembersCtx - **INHERITS** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.web_controller.ClanMembersCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanMembersCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.ClanMembersCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanMembersCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanMembersCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanMembersCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.wgcg.web_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.update (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.wgcg.web_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.wgcg.web_controller.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.web_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.wgcg.web_controller.UserCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.UserCache - **DECLARES_METHOD** -> gui.wgcg.web_controller.UserCache.requestUsers (Runtime class dictionary)
- gui.wgcg.web_controller.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.web_controller.UndefinedState - **INHERITS** -> gui.wgcg.states._State (Runtime class __bases__)
- gui.wgcg.web_controller.UndefinedState - **DECLARES_METHOD** -> gui.wgcg.web_controller.UndefinedState._getNextState (Runtime class dictionary)
- gui.wgcg.web_controller.ResponseCodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgcg.web_controller.HofUserRestoreCtx - **INHERITS** -> gui.wgcg.hof.contexts._BaseHofRequestCtx (Runtime class __bases__)
- gui.wgcg.web_controller.HofUserRestoreCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.HofUserRestoreCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.wgcg.web_controller.ClanRatingsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.web_controller.ClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.ClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanRatingsCtx.getClanIDs (Runtime class dictionary)
- gui.wgcg.web_controller.ClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanRatingsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.wgcg.web_controller.defaultdict - **DECLARES_METHOD** -> gui.wgcg.web_controller.defaultdict.copy (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdStatisticsCtx - **INHERITS** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.web_controller.StrongholdStatisticsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.StrongholdStatisticsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdStatisticsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.StrongholdStatisticsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdStatisticsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.StrongholdStatisticsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdStatisticsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.StrongholdStatisticsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.StrongholdStatisticsCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.StrongholdStatisticsCtx.isCaching (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.invalidate (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.addListener (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.stop (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.fini (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.login (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.removeListener (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.getLimits (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_PROPERTY** -> gui.wgcg.web_controller.IWebController.isStarted (Runtime property descriptor)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.start (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.init (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.changeState (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.getStateID (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.wgcg.web_controller.IWebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.wgcg.web_controller._CACHE_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.web_controller.HofUserExcludeCtx - **INHERITS** -> gui.wgcg.hof.contexts._BaseHofRequestCtx (Runtime class __bases__)
- gui.wgcg.web_controller.HofUserExcludeCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.HofUserExcludeCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.CLAN_APPLICATION_STATES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.web_controller - **IMPORTS** -> gui.clans.formatters (Runtime module namespace reference)
- gui.wgcg.web_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.wgcg.web_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.wgcg.web_controller.ClanCache - **INHERITS** -> helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.wgcg.web_controller.ClanCache - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanCache.set (Runtime class dictionary)
- gui.wgcg.web_controller.ClanCache - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanCache.get (Runtime class dictionary)
- gui.wgcg.web_controller.ClanCache - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanCache.KEYS (Runtime class dictionary)
- gui.wgcg.web_controller.ClanCache - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanCache.clear (Runtime class dictionary)
- gui.wgcg.web_controller.ClanCache - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanCache.write (Runtime class dictionary)
- gui.wgcg.web_controller.ClanCache - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanCache._getCache (Runtime class dictionary)
- gui.wgcg.web_controller.ClanCache - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanCache._setCache (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **INHERITS** -> gui.wgcg.subscriptions.WebListeners (Runtime class __bases__)
- gui.wgcg.web_controller.WebController - **INHERITS** -> skeletons.gui.web.IWebController (Runtime class __bases__)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.invalidate (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.simWGCGEnabled (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.getAccountProfile (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController._WebController__onServerSettingChanged (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.getClanDbID (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.isLoggedOn (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.fini (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.getRequesterConfig (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.simEnableWGCG (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.sendRequest (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.getLimits (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.resyncLogin (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.getWebRequester (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController._onClanCacheRead (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_PROPERTY** -> gui.wgcg.web_controller.WebController.isStarted (Runtime property descriptor)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.start (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.init (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.changeState (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.getClanInfo (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.getAccessTokenData (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.requestUsers (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController._onProxyDataItemShowByDefault (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController._WebController__onClanEnableChanged (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.getClanCommonData (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.stop (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.isAvailable (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController._WebController__cleanDossiers (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.onStateUpdated (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController._onClanMembersListChanged (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.getStateID (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.getClanDossier (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.simEnableClan (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.login (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController._WebController__onClanInfoChanged (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.isEnabled (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.compareStates (Runtime class dictionary)
- gui.wgcg.web_controller.WebController - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.wgcg.web_controller.SYNC_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.web_controller._ClanDossier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.getAppsCount (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestApplicationsCount (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.canIHandleClanInvites (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.hasClanApplication (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestHofUserExclude (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.fini (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.isMyClan (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.resyncInvitesCount (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.resync (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.processRequestResponse (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier._ClanDossier__createInvitesHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.processClanMembersListChange (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier._ClanDossier__changeWebInfo (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier._ClanDossier__clanInviteNotificationHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.getLimits (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier._ClanDossier__applicationHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier._ClanDossier__clanMembersNotificationHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.getClanInfo (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.canAcceptsJoinRequests (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestClanRatings (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier._ClanDossier__clanInvitesHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestHofUserInfo (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestHofUserRestore (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestStrongholdInfo (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestStrongholdStatistics (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier._ClanDossier__clanAppNotificationHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestMembers (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestClanInfo (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.isClanValid (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier._ClanDossier__clanInviteCreatedNotificationHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.processWgncNotification (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestGlobalMapStats (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestProvinces (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.processClanCache (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestInvitationsCount (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.updateClanCache (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.isClanInviteSent (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.isSynced (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier._ClanDossier__requestClanRatings (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.resyncClanInfo (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.requestFavouriteAttributes (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.getDbID (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.hasFreePlaces (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.resyncAppsCount (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier._ClanDossier__clanApplicationHandler (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier._ClanDossier__cantResync (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier.getInvitesCount (Runtime class dictionary)
- gui.wgcg.web_controller._ClanDossier - **DECLARES_METHOD** -> gui.wgcg.web_controller._ClanDossier._ClanDossier__doRequest (Runtime class dictionary)
- gui.wgcg.web_controller.ClanInfoCtx - **INHERITS** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.web_controller.ClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.ClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanInfoCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.web_controller.ClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanInfoCtx.getFields (Runtime class dictionary)
- gui.wgcg.web_controller.ClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanInfoCtx.isCaching (Runtime class dictionary)
- gui.wgcg.web_controller.GetClanAppsCount - **INHERITS** -> gui.wgcg.clan.contexts.ClanApplicationsCtx (Runtime class __bases__)
- gui.wgcg.web_controller.GetClanAppsCount - **DECLARES_METHOD** -> gui.wgcg.web_controller.GetClanAppsCount.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.web_controller.GetClanAppsCount - **DECLARES_METHOD** -> gui.wgcg.web_controller.GetClanAppsCount.isCaching (Runtime class dictionary)
- gui.wgcg.web_controller.GetClanAppsCount - **DECLARES_METHOD** -> gui.wgcg.web_controller.GetClanAppsCount.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller.CONST_CONTAINER - **DECLARES_METHOD** -> gui.wgcg.web_controller.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.wgcg.web_controller.CONST_CONTAINER - **DECLARES_METHOD** -> gui.wgcg.web_controller.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.wgcg.web_controller.CONST_CONTAINER - **DECLARES_METHOD** -> gui.wgcg.web_controller.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.wgcg.web_controller.CONST_CONTAINER - **DECLARES_METHOD** -> gui.wgcg.web_controller.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.wgcg.web_controller.CONST_CONTAINER - **DECLARES_METHOD** -> gui.wgcg.web_controller.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.wgcg.web_controller.CONST_CONTAINER - **DECLARES_METHOD** -> gui.wgcg.web_controller.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.wgcg.web_controller.HofUserInfoCtx - **INHERITS** -> gui.wgcg.hof.contexts._BaseHofRequestCtx (Runtime class __bases__)
- gui.wgcg.web_controller.HofUserInfoCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.HofUserInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller - **IMPORTS** -> gui.clans.items (Runtime module namespace reference)
- gui.wgcg.web_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.wgcg.web_controller.WGNC_DATA_PROXY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.web_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.wgcg.web_controller.GetProvincesCtx - **INHERITS** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.web_controller.GetProvincesCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.GetProvincesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.GetProvincesCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.GetProvincesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.web_controller.GetProvincesCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.GetProvincesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.GetProvincesCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.GetProvincesCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.wgcg.web_controller.GetClanInvitesCount - **INHERITS** -> gui.wgcg.clan.contexts.ClanInvitesCtx (Runtime class __bases__)
- gui.wgcg.web_controller.GetClanInvitesCount - **DECLARES_METHOD** -> gui.wgcg.web_controller.GetClanInvitesCount.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.web_controller.GetClanInvitesCount - **DECLARES_METHOD** -> gui.wgcg.web_controller.GetClanInvitesCount.isCaching (Runtime class dictionary)
- gui.wgcg.web_controller.GetClanInvitesCount - **DECLARES_METHOD** -> gui.wgcg.web_controller.GetClanInvitesCount.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.MyClanAccountProfile - **INHERITS** -> gui.clans.clan_account_profile.ClanAccountProfile (Runtime class __bases__)
- gui.wgcg.web_controller.MyClanAccountProfile - **DECLARES_METHOD** -> gui.wgcg.web_controller.MyClanAccountProfile.resyncBwInfo (Runtime class dictionary)
- gui.wgcg.web_controller.ClanFavouriteAttributesCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.web_controller.ClanFavouriteAttributesCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.web_controller.ClanFavouriteAttributesCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanFavouriteAttributesCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.web_controller.ClanFavouriteAttributesCtx - **DECLARES_METHOD** -> gui.wgcg.web_controller.ClanFavouriteAttributesCtx.getClanID (Runtime class dictionary)
- gui.wgcg.web_controller.WebListeners - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.wgcg.web_controller.WebListeners - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebListeners.addListener (Runtime class dictionary)
- gui.wgcg.web_controller.WebListeners - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebListeners.notify (Runtime class dictionary)
- gui.wgcg.web_controller.WebListeners - **DECLARES_METHOD** -> gui.wgcg.web_controller.WebListeners.getListenersIterator (Runtime class dictionary)