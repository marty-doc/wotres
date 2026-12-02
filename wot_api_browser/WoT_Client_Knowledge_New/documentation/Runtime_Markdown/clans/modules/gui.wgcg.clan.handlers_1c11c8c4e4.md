# gui.wgcg.clan.handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.wgcg.clan.handlers
- **Objects:** 52
- **Updated:** 2026-12-02 11:17:50

## Objects

### gui.wgcg.clan.handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/clan/handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountClanRatingsCtx", 
    "ClanRatingsCtx", 
    "ClanRequestHandlers", 
    "GetFrontsCtx", 
    "RequestHandlers", 
    "WebRequestDataType", 
    "items", 
    "partial"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.AccountClanRatingsCtx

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
    "gui.wgcg.base.contexts.AccountsInfoBaseCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.AccountClanRatingsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.AccountClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.AccountClanRatingsCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.AccountClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.AccountClanRatingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.AccountClanRatingsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRatingsCtx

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRatingsCtx.getClanIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRatingsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRatingsCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRatingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRatingsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_ClanRequestHandlers__acceptApplication", 
    "_ClanRequestHandlers__acceptInvite", 
    "_ClanRequestHandlers__accountApplications", 
    "_ClanRequestHandlers__createApplications", 
    "_ClanRequestHandlers__createInvites", 
    "_ClanRequestHandlers__declineApplication", 
    "_ClanRequestHandlers__declineInvite", 
    "_ClanRequestHandlers__declineInvites", 
    "_ClanRequestHandlers__doClanRequest", 
    "_ClanRequestHandlers__doFail", 
    "_ClanRequestHandlers__doTotalRequest", 
    "_ClanRequestHandlers__getAccountApplications", 
    "_ClanRequestHandlers__getAccountInvites", 
    "_ClanRequestHandlers__getClanAccounts", 
    "_ClanRequestHandlers__getClanApplications", 
    "_ClanRequestHandlers__getClanFavoriteAttributes", 
    "_ClanRequestHandlers__getClanGlobalMapStats", 
    "_ClanRequestHandlers__getClanInfo", 
    "_ClanRequestHandlers__getClanInvitations", 
    "_ClanRequestHandlers__getClanInvites", 
    "_ClanRequestHandlers__getClanMembers", 
    "_ClanRequestHandlers__getClanMembersRating", 
    "_ClanRequestHandlers__getClanRatings", 
    "_ClanRequestHandlers__getClansInfo", 
    "_ClanRequestHandlers__getGMFronts", 
    "_ClanRequestHandlers__getProvinces", 
    "_ClanRequestHandlers__getRecommendedClans", 
    "_ClanRequestHandlers__getStrongholdEventClanInfo", 
    "_ClanRequestHandlers__getStrongholdEventSettings", 
    "_ClanRequestHandlers__getStrongholdInfo", 
    "_ClanRequestHandlers__searchClans", 
    "_onClansReceived", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__acceptApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__acceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__accountApplications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__createApplications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__createInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__declineApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__declineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__declineInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__doClanRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, methodName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__doFail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, reason, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__doTotalRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback, methodName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getAccountApplications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getAccountInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanAccounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanApplications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanFavoriteAttributes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanGlobalMapStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanMembers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanMembersRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanRatings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClansInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getGMFronts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getProvinces

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getRecommendedClans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventClanInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getStrongholdInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__searchClans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers._onClansReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clansResponse, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.ClanRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.GetFrontsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getProvincesIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.GetFrontsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.GetFrontsCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.GetFrontsCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.GetFrontsCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.GetFrontsCtx.getProvincesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.GetFrontsCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.GetFrontsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.handlers.GetFrontsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.RequestHandlers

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.WebRequestDataType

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.handlers.partial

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.wgcg.clan.handlers.RequestHandlers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.clan.handlers.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.clan.handlers.AccountClanRatingsCtx - **INHERITS** -> gui.wgcg.base.contexts.AccountsInfoBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.handlers.AccountClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.AccountClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.handlers.AccountClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.AccountClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.handlers.AccountClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.AccountClanRatingsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.handlers - **IMPORTS** -> gui.clans.items (Runtime module namespace reference)
- gui.wgcg.clan.handlers.GetFrontsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.handlers.GetFrontsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.GetFrontsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.handlers.GetFrontsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.GetFrontsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.handlers.GetFrontsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.GetFrontsCtx.getProvincesIDs (Runtime class dictionary)
- gui.wgcg.clan.handlers.GetFrontsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.GetFrontsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.handlers.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanInfo (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getProvinces (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__declineInvites (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__createInvites (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getRecommendedClans (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanInvitations (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__accountApplications (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanApplications (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanRatings (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanAccounts (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventClanInfo (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClansInfo (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanGlobalMapStats (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanFavoriteAttributes (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._onClansReceived (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__doFail (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__doClanRequest (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanMembersRating (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanInvites (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getGMFronts (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__createApplications (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getAccountInvites (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__searchClans (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__declineApplication (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__acceptApplication (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__acceptInvite (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__declineInvite (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__doTotalRequest (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getAccountApplications (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getStrongholdInfo (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventSettings (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanMembers (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRatingsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.handlers.ClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRatingsCtx.getClanIDs (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.handlers.ClanRatingsCtx.getDefDataObj (Runtime class dictionary)