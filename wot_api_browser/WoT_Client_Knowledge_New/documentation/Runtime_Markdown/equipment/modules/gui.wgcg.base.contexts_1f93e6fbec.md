# gui.wgcg.base.contexts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgcg.base.contexts
- **Objects:** 66
- **Updated:** 2026-12-02 11:17:49

## Objects

### gui.wgcg.base.contexts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/base/contexts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AccountsInfoBaseCtx", 
    "CommonWebRequestCtx", 
    "CreateApplicationCtx", 
    "DEFAULT_COOLDOWN", 
    "IItemsCache", 
    "LogInCtx", 
    "LogOutCtx", 
    "PaginatorCtx", 
    "PingCtx", 
    "ReprInjector", 
    "RequestCtx", 
    "TotalInfoCtx", 
    "WebRequestDataType", 
    "dependency", 
    "items", 
    "makeTupleByDict"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.AccountsInfoBaseCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getAccountsIDs"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.AccountsInfoBaseCtx.getAccountsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.AccountsInfoBaseCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.CommonWebRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_getOwnClanDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.CommonWebRequestCtx._getOwnClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Localization and Text

### gui.wgcg.base.contexts.CommonWebRequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.CommonWebRequestCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.CommonWebRequestCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.CommonWebRequestCtx.getFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.CommonWebRequestCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.CommonWebRequestCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.CommonWebRequestCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Clans and Team Play, User Interface, Localization and Text

### gui.wgcg.base.contexts.CreateApplicationCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getClanDbIDs", 
    "getComment", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.CreateApplicationCtx.getClanDbIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CreateApplicationCtx"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.wgcg.base.contexts.CreateApplicationCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CreateApplicationCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.CreateApplicationCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CreateApplicationCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.CreateApplicationCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CreateApplicationCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.CreateApplicationCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CreateApplicationCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.CreateApplicationCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.CreateApplicationCtx"
}

**Additional Topics:** User Interface, Localization and Text, Security and Validation

### gui.wgcg.base.contexts.DEFAULT_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.IItemsCache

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

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.base.contexts.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.wgcg.base.contexts.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.base.contexts.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.base.contexts.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text

### gui.wgcg.base.contexts.LogInCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getRequestType", 
    "getTokenID", 
    "getUserDatabaseID", 
    "isJwt"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.LogInCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.LogInCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.LogInCtx.getTokenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.LogInCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.LogInCtx.getUserDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.LogInCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.LogInCtx.isJwt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.LogInCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.LogOutCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.LogOutCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.LogOutCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.PaginatorCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "getLimit", 
    "getOffset", 
    "getTotalCount", 
    "isGetTotalCount"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.PaginatorCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.PaginatorCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.PaginatorCtx.getFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.PaginatorCtx.getLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.PaginatorCtx.getOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.PaginatorCtx.getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.PaginatorCtx.isGetTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.PingCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getRequestType", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.PingCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.PingCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.PingCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.PingCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.ReprInjector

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

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.ReprInjector"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.ReprInjector"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.RequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_callback", 
    "_waitingID", 
    "clear", 
    "getCooldown", 
    "getRequestType", 
    "getSingulizerKey", 
    "getWaitingID", 
    "isProcessing", 
    "onResponseReceived", 
    "setWaitingID", 
    "startProcessing", 
    "stopProcessing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.RequestCtx.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.RequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.RequestCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.RequestCtx.getSingulizerKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.RequestCtx.getWaitingID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.RequestCtx.isProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.RequestCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.RequestCtx.setWaitingID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waitingID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.RequestCtx.startProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.RequestCtx.stopProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.TotalInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getID"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.TotalInfoCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.TotalInfoCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.TotalInfoCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.TotalInfoCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.TotalInfoCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.base.contexts.TotalInfoCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.base.contexts.WebRequestDataType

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

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.base.contexts.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- gui.wgcg.base.contexts.CreateApplicationCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.CreateApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CreateApplicationCtx.getClanDbIDs (Runtime class dictionary)
- gui.wgcg.base.contexts.CreateApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CreateApplicationCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.base.contexts.CreateApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CreateApplicationCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.base.contexts.CreateApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CreateApplicationCtx.getComment (Runtime class dictionary)
- gui.wgcg.base.contexts.CreateApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CreateApplicationCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.CreateApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CreateApplicationCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.TotalInfoCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.TotalInfoCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.TotalInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.TotalInfoCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.TotalInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.TotalInfoCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.TotalInfoCtx.getID (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.base.contexts.RequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.RequestCtx.onResponseReceived (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.RequestCtx.getWaitingID (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.RequestCtx.clear (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.RequestCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.RequestCtx.getSingulizerKey (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.RequestCtx.isProcessing (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.RequestCtx.stopProcessing (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.RequestCtx.setWaitingID (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.RequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.RequestCtx.startProcessing (Runtime class dictionary)
- gui.wgcg.base.contexts.AccountsInfoBaseCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.AccountsInfoBaseCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.AccountsInfoBaseCtx.getAccountsIDs (Runtime class dictionary)
- gui.wgcg.base.contexts - **IMPORTS** -> gui.clans.items (Runtime module namespace reference)
- gui.wgcg.base.contexts.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.base.contexts.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.base.contexts.ReprInjector - **DECLARES_METHOD** -> gui.wgcg.base.contexts.ReprInjector.simple (Runtime class dictionary)
- gui.wgcg.base.contexts.ReprInjector - **DECLARES_METHOD** -> gui.wgcg.base.contexts.ReprInjector.withParent (Runtime class dictionary)
- gui.wgcg.base.contexts.LogOutCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.LogOutCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.LogOutCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.base.contexts - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.wgcg.base.contexts.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.wgcg.base.contexts.IItemsCache - **DECLARES_PROPERTY** -> gui.wgcg.base.contexts.IItemsCache.waitForSync (Runtime property descriptor)
- gui.wgcg.base.contexts.IItemsCache - **DECLARES_PROPERTY** -> gui.wgcg.base.contexts.IItemsCache.items (Runtime property descriptor)
- gui.wgcg.base.contexts.IItemsCache - **DECLARES_PROPERTY** -> gui.wgcg.base.contexts.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.wgcg.base.contexts.IItemsCache - **DECLARES_METHOD** -> gui.wgcg.base.contexts.IItemsCache.update (Runtime class dictionary)
- gui.wgcg.base.contexts.IItemsCache - **DECLARES_METHOD** -> gui.wgcg.base.contexts.IItemsCache.fini (Runtime class dictionary)
- gui.wgcg.base.contexts.IItemsCache - **DECLARES_METHOD** -> gui.wgcg.base.contexts.IItemsCache.init (Runtime class dictionary)
- gui.wgcg.base.contexts.IItemsCache - **DECLARES_METHOD** -> gui.wgcg.base.contexts.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.LogInCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.LogInCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.LogInCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.base.contexts.LogInCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.LogInCtx.getUserDatabaseID (Runtime class dictionary)
- gui.wgcg.base.contexts.LogInCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.LogInCtx.isJwt (Runtime class dictionary)
- gui.wgcg.base.contexts.LogInCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.LogInCtx.getTokenID (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.PaginatorCtx.getOffset (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.PaginatorCtx.getLimit (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.PaginatorCtx.getTotalCount (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.PaginatorCtx.isGetTotalCount (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.PaginatorCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.PaginatorCtx.getFields (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.PaginatorCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.PingCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.PingCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.PingCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.base.contexts.PingCtx - **DECLARES_METHOD** -> gui.wgcg.base.contexts.PingCtx.isCaching (Runtime class dictionary)