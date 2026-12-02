# gui.wgcg.loadouts_assistant.handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgcg.loadouts_assistant.handlers
- **Objects:** 14
- **Updated:** 2026-12-02 11:17:55

## Objects

### gui.wgcg.loadouts_assistant.handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/loadouts_assistant/handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Callable", 
    "LoadoutsAssistantCtx", 
    "LoadoutsAssistantRequestHandlers", 
    "RequestHandlers", 
    "WebRequestDataType"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.loadouts_assistant.handlers.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Python API and Object Model

### gui.wgcg.loadouts_assistant.handlers.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.loadouts_assistant.handlers.Callable"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Python API and Object Model

### gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LOADOUT_TYPES", 
    "getClientCacheUpdatedAt", 
    "getLoadoutTypes", 
    "getLoadoutTypesForRequest", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx.getClientCacheUpdatedAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx.getLoadoutTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx.getLoadoutTypesForRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx"
}

**Additional Topics:** Events and Handlers, User Interface, Security and Validation

### gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_LoadoutsAssistantRequestHandlers__getLoadouts", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantRequestHandlers._LoadoutsAssistantRequestHandlers__getLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.loadouts_assistant.handlers.RequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.wgcg.loadouts_assistant.handlers.WebRequestDataType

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

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

## Relationships

- gui.wgcg.loadouts_assistant.handlers.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.handlers.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.handlers.Callable - **DECLARES_METHOD** -> gui.wgcg.loadouts_assistant.handlers.Callable._gorg (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx - **DECLARES_METHOD** -> gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx.getLoadoutTypes (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx - **DECLARES_METHOD** -> gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx.getLoadoutTypesForRequest (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx - **DECLARES_METHOD** -> gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx.getClientCacheUpdatedAt (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx - **DECLARES_METHOD** -> gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx - **DECLARES_METHOD** -> gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.handlers.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.loadouts_assistant.handlers.LoadoutsAssistantRequestHandlers._LoadoutsAssistantRequestHandlers__getLoadouts (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.handlers.RequestHandlers - **INHERITS** -> __builtin__.object (Runtime class __bases__)