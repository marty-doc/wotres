# gui.wgcg.gift_system.contexts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgcg.gift_system.contexts
- **Objects:** 51
- **Updated:** 2026-12-02 11:17:53

## Objects

### gui.wgcg.gift_system.contexts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/gift_system/contexts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CommonWebRequestCtx", 
    "GiftSystemSendGiftCtx", 
    "GiftSystemStateCtx", 
    "GiftsWebState", 
    "SendGiftResponse", 
    "WebRequestDataType", 
    "_logger", 
    "_packEventWebState", 
    "logging", 
    "makeTupleByDict", 
    "time", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx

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

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx._getOwnClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Localization and Text

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Clans and Team Play, User Interface, Localization and Text

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getEntitlementCode", 
    "getMetaInfo", 
    "getReceiverID", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getEntitlementCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getMetaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getReceiverID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Security and Validation

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Localization and Text

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getReqEventIds", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getReqEventIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Security and Validation

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Localization and Text

### gui.wgcg.gift_system.contexts.GiftsWebState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GiftsWebState(sendLimit, expireTime, expireDelta, executionTime, state)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "executionTime", 
    "expireDelta", 
    "expireTime", 
    "sendLimit", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftsWebState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftsWebState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GiftsWebState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftsWebState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GiftsWebState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftsWebState.executionTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftsWebState.expireDelta

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftsWebState.expireTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftsWebState.sendLimit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.GiftsWebState.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.SendGiftResponse

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SendGiftResponse(state, receiverID, outCount, entitlementCode, meta, executionTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entitlementCode", 
    "executionTime", 
    "meta", 
    "outCount", 
    "receiverID", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.SendGiftResponse._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.SendGiftResponse._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SendGiftResponse object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.SendGiftResponse._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SendGiftResponse object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.SendGiftResponse.entitlementCode

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.SendGiftResponse.executionTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.SendGiftResponse.meta

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.SendGiftResponse.outCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.SendGiftResponse.receiverID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.SendGiftResponse.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.WebRequestDataType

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

### gui.wgcg.gift_system.contexts._logger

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

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics, Platform and System Integration

### gui.wgcg.gift_system.contexts._packEventWebState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Platform and System Integration

### gui.wgcg.gift_system.contexts.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

## Relationships

- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getReceiverID (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.isCaching (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getMetaInfo (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getEntitlementCode (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.gift_system.contexts - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.wgcg.gift_system.contexts.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.gift_system.contexts.GiftsWebState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.wgcg.gift_system.contexts.GiftsWebState - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftsWebState._make (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftsWebState - **DECLARES_PROPERTY** -> gui.wgcg.gift_system.contexts.GiftsWebState.expireTime (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.GiftsWebState - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftsWebState._replace (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftsWebState - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftsWebState._asdict (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftsWebState - **DECLARES_PROPERTY** -> gui.wgcg.gift_system.contexts.GiftsWebState.expireDelta (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.GiftsWebState - **DECLARES_PROPERTY** -> gui.wgcg.gift_system.contexts.GiftsWebState.executionTime (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.GiftsWebState - **DECLARES_PROPERTY** -> gui.wgcg.gift_system.contexts.GiftsWebState.state (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.GiftsWebState - **DECLARES_PROPERTY** -> gui.wgcg.gift_system.contexts.GiftsWebState.sendLimit (Runtime property descriptor)
- gui.wgcg.gift_system.contexts - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgcg.gift_system.contexts - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.gift_system.contexts - **IMPORTS** -> time (Runtime module namespace reference)
- gui.wgcg.gift_system.contexts.SendGiftResponse - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.wgcg.gift_system.contexts.SendGiftResponse - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.SendGiftResponse._make (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.SendGiftResponse - **DECLARES_PROPERTY** -> gui.wgcg.gift_system.contexts.SendGiftResponse.entitlementCode (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.SendGiftResponse - **DECLARES_PROPERTY** -> gui.wgcg.gift_system.contexts.SendGiftResponse.outCount (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.SendGiftResponse - **DECLARES_PROPERTY** -> gui.wgcg.gift_system.contexts.SendGiftResponse.receiverID (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.SendGiftResponse - **DECLARES_PROPERTY** -> gui.wgcg.gift_system.contexts.SendGiftResponse.meta (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.SendGiftResponse - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.SendGiftResponse._asdict (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.SendGiftResponse - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.SendGiftResponse._replace (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.SendGiftResponse - **DECLARES_PROPERTY** -> gui.wgcg.gift_system.contexts.SendGiftResponse.executionTime (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.SendGiftResponse - **DECLARES_PROPERTY** -> gui.wgcg.gift_system.contexts.SendGiftResponse.state (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemStateCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getReqEventIds (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemStateCtx.isCaching (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemStateCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx - **DECLARES_METHOD** -> gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getDefDataObj (Runtime class dictionary)