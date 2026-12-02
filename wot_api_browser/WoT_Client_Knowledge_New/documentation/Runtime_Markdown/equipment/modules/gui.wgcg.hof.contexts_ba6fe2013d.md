# gui.wgcg.hof.contexts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgcg.hof.contexts
- **Objects:** 23
- **Updated:** 2026-12-02 11:17:54

## Objects

### gui.wgcg.hof.contexts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/hof/contexts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CommonWebRequestCtx", 
    "HofUserExcludeCtx", 
    "HofUserInfoCtx", 
    "HofUserRestoreCtx", 
    "WebRequestDataType", 
    "_BaseHofRequestCtx", 
    "items", 
    "makeTupleByDict"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.hof.contexts.CommonWebRequestCtx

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

### gui.wgcg.hof.contexts.CommonWebRequestCtx._getOwnClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Localization and Text

### gui.wgcg.hof.contexts.CommonWebRequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts.CommonWebRequestCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts.CommonWebRequestCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts.CommonWebRequestCtx.getFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts.CommonWebRequestCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts.CommonWebRequestCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts.CommonWebRequestCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Clans and Team Play, User Interface, Localization and Text

### gui.wgcg.hof.contexts.HofUserExcludeCtx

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

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.hof.contexts.HofUserExcludeCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts.HofUserExcludeCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts.HofUserInfoCtx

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

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.hof.contexts.HofUserInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts.HofUserInfoCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts.HofUserRestoreCtx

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

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.wgcg.hof.contexts.HofUserRestoreCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts.HofUserRestoreCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts.WebRequestDataType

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

### gui.wgcg.hof.contexts._BaseHofRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts._BaseHofRequestCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts._BaseHofRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts._BaseHofRequestCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts._BaseHofRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts._BaseHofRequestCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts._BaseHofRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.hof.contexts._BaseHofRequestCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.hof.contexts._BaseHofRequestCtx"
}

**Additional Topics:** Client-Server Communication, Clans and Team Play, User Interface, Localization and Text

### gui.wgcg.hof.contexts.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- gui.wgcg.hof.contexts.HofUserInfoCtx - **INHERITS** -> gui.wgcg.hof.contexts._BaseHofRequestCtx (Runtime class __bases__)
- gui.wgcg.hof.contexts.HofUserInfoCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts.HofUserInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.hof.contexts - **IMPORTS** -> gui.clans.items (Runtime module namespace reference)
- gui.wgcg.hof.contexts.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.hof.contexts.HofUserExcludeCtx - **INHERITS** -> gui.wgcg.hof.contexts._BaseHofRequestCtx (Runtime class __bases__)
- gui.wgcg.hof.contexts.HofUserExcludeCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts.HofUserExcludeCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.hof.contexts._BaseHofRequestCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.hof.contexts._BaseHofRequestCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts._BaseHofRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.hof.contexts._BaseHofRequestCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts._BaseHofRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.hof.contexts._BaseHofRequestCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts._BaseHofRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.hof.contexts._BaseHofRequestCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts._BaseHofRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.hof.contexts.CommonWebRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.hof.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.hof.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.hof.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.hof.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.hof.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.wgcg.hof.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.wgcg.hof.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.hof.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.hof.contexts.HofUserRestoreCtx - **INHERITS** -> gui.wgcg.hof.contexts._BaseHofRequestCtx (Runtime class __bases__)
- gui.wgcg.hof.contexts.HofUserRestoreCtx - **DECLARES_METHOD** -> gui.wgcg.hof.contexts.HofUserRestoreCtx.getRequestType (Runtime class dictionary)