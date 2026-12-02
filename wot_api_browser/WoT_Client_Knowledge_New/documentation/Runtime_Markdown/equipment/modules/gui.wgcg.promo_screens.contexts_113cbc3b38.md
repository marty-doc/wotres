# gui.wgcg.promo_screens.contexts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgcg.promo_screens.contexts
- **Objects:** 61
- **Updated:** 2026-12-02 11:17:56

## Objects

### gui.wgcg.promo_screens.contexts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/promo_screens/contexts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BasePromoTeaserRequestCtx", 
    "CommonWebRequestCtx", 
    "ILoginManager", 
    "PromoDataParser", 
    "PromoGetTeaserRequestCtx", 
    "PromoGetUnreadCountRequestCtx", 
    "PromoSendActionLogCtx", 
    "PromoSendTeaserShownRequestCtx", 
    "TYPE_CHECKING", 
    "WebRequestDataType", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BasePromoTeaserRequestCtx__loginManager", 
    "getAdditionalData", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Clans and Team Play, Localization and Text

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx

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

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx._getOwnClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Localization and Text

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Clans and Team Play, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Events and Handlers, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols, Social Features and Communication

### gui.wgcg.promo_screens.contexts.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.promo_screens.contexts.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Events and Handlers, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.ILoginManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.PromoDataParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ALL_FIELDS_MAP", 
    "_BOOL_FIELDS", 
    "_DATA_FIELDS_MAP", 
    "_DATA_FIELD_NAME", 
    "_INT64_FIELDS", 
    "_INT_FIELDS", 
    "_PromoDataParser__abstractParse", 
    "_PromoDataParser__extractFromArray", 
    "_PromoDataParser__extractFromXML", 
    "parse", 
    "parseXML"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.PromoDataParser._PromoDataParser__abstractParse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, extractor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoDataParser"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.PromoDataParser._PromoDataParser__extractFromArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoDataParser"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.PromoDataParser._PromoDataParser__extractFromXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoDataParser"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.PromoDataParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoDataParser"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.PromoDataParser.parseXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoDataParser"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getAdditionalData", 
    "getDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx.getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getCount", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getActionData", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.getActionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx"
}

**Additional Topics:** User Interface, Localization and Text, Security and Validation

### gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Localization and Text

### gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getPromoID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx.getPromoID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

### gui.wgcg.promo_screens.contexts.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.promo_screens.contexts.WebRequestDataType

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

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text, Missions and Objectives

## Relationships

- gui.wgcg.promo_screens.contexts.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.writePreferences (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_PROPERTY** -> gui.wgcg.promo_screens.contexts.ILoginManager.servers (Runtime property descriptor)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.fini (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_PROPERTY** -> gui.wgcg.promo_screens.contexts.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_PROPERTY** -> gui.wgcg.promo_screens.contexts.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.init (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.stopWgc (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.getPreference (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.ILoginManager - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.isCaching (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoSendActionLogCtx.getActionData (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.getAdditionalData (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx - **INHERITS** -> gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx.getAdditionalData (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoGetTeaserRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoDataParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.PromoDataParser - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoDataParser.parseXML (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoDataParser - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoDataParser._PromoDataParser__abstractParse (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoDataParser - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoDataParser.parse (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoDataParser - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoDataParser._PromoDataParser__extractFromArray (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoDataParser - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoDataParser._PromoDataParser__extractFromXML (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx - **INHERITS** -> gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoGetUnreadCountRequestCtx.getCount (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx - **INHERITS** -> gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx (Runtime class __bases__)
- gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx.getPromoID (Runtime class dictionary)
- gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx - **DECLARES_METHOD** -> gui.wgcg.promo_screens.contexts.PromoSendTeaserShownRequestCtx.getRequestType (Runtime class dictionary)