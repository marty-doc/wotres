# gui.wgcg.clan_supply.contexts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.wgcg.clan_supply.contexts
- **Objects:** 34
- **Updated:** 2026-12-02 11:17:50

## Objects

### gui.wgcg.clan_supply.contexts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/clan_supply/contexts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ClaimRewardsCtx", 
    "CommonWebRequestCtx", 
    "PostQuestsInfoCtx", 
    "ProgressionProgressCtx", 
    "ProgressionSettingsCtx", 
    "PurchaseProgressionStageCtx", 
    "QuestsInfoCtx", 
    "WebRequestDataType", 
    "_logger", 
    "clan_supply", 
    "logging", 
    "makeTupleByDict", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.ClaimRewardsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.wgcg.clan_supply.contexts.ClaimRewardsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.ClaimRewardsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.ClaimRewardsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.ClaimRewardsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.wgcg.clan_supply.contexts.CommonWebRequestCtx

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.CommonWebRequestCtx._getOwnClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.getFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.PostQuestsInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.clan_supply.contexts.QuestsInfoCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.clan_supply.contexts.PostQuestsInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.PostQuestsInfoCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.ProgressionProgressCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.wgcg.clan_supply.contexts.ProgressionProgressCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.ProgressionProgressCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.wgcg.clan_supply.contexts.ProgressionProgressCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.ProgressionProgressCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.ProgressionProgressCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.ProgressionProgressCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRequestArgs", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx.getRequestArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.wgcg.clan_supply.contexts.QuestsInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.clan_supply.contexts.QuestsInfoCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.QuestsInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.clan_supply.contexts.QuestsInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.QuestsInfoCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts.QuestsInfoCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan_supply.contexts.QuestsInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.wgcg.clan_supply.contexts.WebRequestDataType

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan_supply.contexts._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Logging and Diagnostics

### gui.wgcg.clan_supply.contexts.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

## Relationships

- gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.PurchaseProgressionStageCtx.getRequestArgs (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.PostQuestsInfoCtx - **INHERITS** -> gui.wgcg.clan_supply.contexts.QuestsInfoCtx (Runtime class __bases__)
- gui.wgcg.clan_supply.contexts.PostQuestsInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.PostQuestsInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.wgcg.clan_supply.contexts.ProgressionProgressCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan_supply.contexts.ProgressionProgressCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.ProgressionProgressCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.ProgressionProgressCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.ProgressionProgressCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.ProgressionProgressCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.ProgressionProgressCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgcg.clan_supply.contexts.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.clan_supply.contexts.QuestsInfoCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan_supply.contexts.QuestsInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.QuestsInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.QuestsInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.QuestsInfoCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.QuestsInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.QuestsInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.ProgressionSettingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.CommonWebRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.clan_supply.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.wgcg.clan_supply.contexts.ClaimRewardsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan_supply.contexts.ClaimRewardsCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.ClaimRewardsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts.ClaimRewardsCtx - **DECLARES_METHOD** -> gui.wgcg.clan_supply.contexts.ClaimRewardsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan_supply.contexts - **IMPORTS** -> gui.clans.data_wrapper.clan_supply (Runtime module namespace reference)