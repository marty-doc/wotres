# gui.clans.clan_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.clan_helpers
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:48

## Objects

### gui.clans.clan_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/clan_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 73, 
  "attribute_names": [
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_ALREADY_IN_CLAN_ERROR", 
    "AcceptInviteCtx", 
    "AccountInvitesCtx", 
    "CLAN_INVITE_STATES", 
    "CONST_CONTAINER", 
    "COUNT_THRESHOLD", 
    "CachedValue", 
    "ClanCache", 
    "ClanFinder", 
    "ClanInviteWrapper", 
    "ClanInvitesPaginator", 
    "ClanListener", 
    "ClanPersonalInviteWrapper", 
    "ClanPersonalInvitesPaginator", 
    "ClanRatingsCtx", 
    "ClansInfoCtx", 
    "DATA_UNAVAILABLE_PLACEHOLDER", 
    "DIALOGS", 
    "DeclineInviteCtx", 
    "DeclineInvitesCtx", 
    "Event", 
    "FileLocalCache", 
    "GUI_SETTINGS", 
    "GetRecommendedClansCtx", 
    "I18nConfirmDialogMeta", 
    "ILobbyContext", 
    "ISettingsCore", 
    "IWebController", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "ListPaginator", 
    "PERSONAL_INVITES_COUNT_THRESHOLD", 
    "RATINGS_NOT_FOUND_ERROR", 
    "RES_ICONS", 
    "ResponseCodes", 
    "SearchClansCtx", 
    "SystemMessages", 
    "UsersInfoHelper", 
    "_RequestData", 
    "_getWgshHost", 
    "adisp_async", 
    "adisp_process", 
    "datetime", 
    "dependency", 
    "formatters", 
    "getPlayerDatabaseID", 
    "getPlayerName", 
    "getStrongholdBattlesListUrl", 
    "getStrongholdChangeModeUrl", 
    "getStrongholdClanCardUrl", 
    "getStrongholdUrl", 
    "i18n", 
    "icons", 
    "interfaces", 
    "isClansTabReplaceStrongholds", 
    "isInClanEnterCooldown", 
    "isLeaguesEnabled", 
    "isStrongholdsEnabled", 
    "items", 
    "namedtuple", 
    "showAcceptClanInviteDialog", 
    "showClanInviteSystemMsg", 
    "sortByFields", 
    "text_styles", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ACCOUNT_ALREADY_IN_CLAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Account already invited

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ACCOUNT_ALREADY_IN_CLAN_ERROR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

409

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.AcceptInviteCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getInviteDbID", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.AcceptInviteCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.AcceptInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.AcceptInviteCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.AcceptInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.AcceptInviteCtx.getInviteDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.AcceptInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.AcceptInviteCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.AcceptInviteCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.AcceptInviteCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.AcceptInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Social Features and Communication

### gui.clans.clan_helpers.AccountInvitesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getAccountDbID", 
    "getDataObj", 
    "getRequestType", 
    "getStatuses", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.AccountInvitesCtx.getAccountDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.AccountInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.AccountInvitesCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.AccountInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.AccountInvitesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.AccountInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.AccountInvitesCtx.getStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.AccountInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.AccountInvitesCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.AccountInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Social Features and Communication

### gui.clans.clan_helpers.CLAN_INVITE_STATES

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.CLAN_INVITE_STATES.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.CLAN_INVITE_STATES"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.COUNT_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.CachedValue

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

### gui.clans.clan_helpers.CachedValue._now

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.CachedValue.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.CachedValue.getCachedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.CachedValue.isExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.CachedValue.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.CachedValue.sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.CachedValue"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanCache.KEYS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanCache.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanCache.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanCache.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanFinder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_invalidateMapping", 
    "_request", 
    "canMoveLeft", 
    "canMoveRight", 
    "getItemByID", 
    "getLastResult", 
    "getLastStatus", 
    "getPattern", 
    "getTotalCount", 
    "hasSuccessRequest", 
    "isRecommended", 
    "isSynced", 
    "requestLastSuccess", 
    "setPattern", 
    "setRecommended"
  ], 
  "bases": [
    "gui.shared.utils.ListPaginator.ListPaginator", 
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanFinder._invalidateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.clans.clan_helpers.ClanFinder._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.ClanFinder.canMoveLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanFinder.canMoveRight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanFinder.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanFinder.getLastResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanFinder.getLastStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanFinder.getPattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanFinder.getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanFinder.hasSuccessRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.ClanFinder.isRecommended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanFinder.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanFinder.requestLastSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.ClanFinder.setPattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pattern)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanFinder.setRecommended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isRecommended)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanInviteWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "account", 
    "awgExp", 
    "battlesCount", 
    "createdAt", 
    "getAccountDbID", 
    "getAccountName", 
    "getBattleXpAvg", 
    "getBattlesCount", 
    "getBattlesPerformanceAvg", 
    "getChangedBy", 
    "getChangerDbID", 
    "getChangerName", 
    "getClanDbID", 
    "getComment", 
    "getCreatedAt", 
    "getDbID", 
    "getPersonalRating", 
    "getSenderDbID", 
    "getSenderName", 
    "getStatus", 
    "getStatusCode", 
    "getUpdatedAt", 
    "invite", 
    "message", 
    "personalRating", 
    "sender", 
    "sent", 
    "setChangerName", 
    "setInvite", 
    "setSender", 
    "setSenderName", 
    "setStatusCode", 
    "setUserName", 
    "status", 
    "updatedAt", 
    "userName", 
    "wins"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.awgExp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.createdAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getAccountDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getAccountName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getBattleXpAvg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getBattlesPerformanceAvg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanInviteWrapper.getChangedBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getChangerDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getChangerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getCreatedAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getPersonalRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getSenderDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getSenderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getStatusCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.getUpdatedAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.invite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.message

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.personalRating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.sender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.sent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.setChangerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.setInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.setSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sender)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.setSenderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.setStatusCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.updatedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanInviteWrapper.wins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.ClanListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "settingsCore", 
    "startClanListening", 
    "stopClanListening", 
    "webCtrl"
  ], 
  "bases": [
    "gui.clans.interfaces.IClanListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.ClanListener.startClanListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.ClanListener.stopClanListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.ClanRatingsCtx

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanRatingsCtx.getClanIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanRatingsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanRatingsCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ClanRatingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ClanRatingsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.DATA_UNAVAILABLE_PLACEHOLDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

--

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.DIALOGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1126, 
  "attribute_names": [
    "ACCOUNTCOMPLETION_ACCOUNTALREADYHASEMAIL", 
    "ACCOUNTCOMPLETION_ACTIVATE_BUTTON", 
    "ACCOUNTCOMPLETION_ACTIVATE_COUNTDOWNTEXT", 
    "ACCOUNTCOMPLETION_ACTIVATE_ENTERCREDENTIALSAGAIN", 
    "ACCOUNTCOMPLETION_ACTIVATE_KEYDIED", 
    "ACCOUNTCOMPLETION_ACTIVATE_KEYERROR", 
    "ACCOUNTCOMPLETION_ACTIVATE_MISSPELL", 
    "ACCOUNTCOMPLETION_ACTIVATE_TEXT", 
    "ACCOUNTCOMPLETION_ACTIVATE_TITLE", 
    "ACCOUNTCOMPLETION_ACTIVATE_TOOMANYINCORRECTTRIES", 
    "ACCOUNTCOMPLETION_ADD", 
    "ACCOUNTCOMPLETION_ALREADYLINKED_SUBTITLE", 
    "ACCOUNTCOMPLETION_ALREADYLINKED_TITLE", 
    "ACCOUNTCOMPLETION_CANCEL", 
    "ACCOUNTCOMPLETION_EMAILALREADYTAKEN", 
    "ACCOUNTCOMPLETION_EMAILFORBIDDEN", 
    "ACCOUNTCOMPLETION_EMAILISTOOLONG", 
    "ACCOUNTCOMPLETION_EMAILISTOOSHORT", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ALREADYCONFIRMED_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ALREADYCONFIRMED_TITLE", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ERROR_CODEALREADYSENT", 
    "ACCOUNTCOMPLETION_EMAILPROVIDERBANNED", 
    "ACCOUNTCOMPLETION_EMAILRESTRICTEDBYCOUNTRY", 
    "ACCOUNTCOMPLETION_EMAILRESTRICTEDBYCOUNTRYHEADER", 
    "ACCOUNTCOMPLETION_EMAIL_FIELDNAME", 
    "ACCOUNTCOMPLETION_EMAIL_FIELDPLACEHOLDER", 
    "ACCOUNTCOMPLETION_EMAIL_FULLACCESS_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAIL_FULLACCESS_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLE", 
    "ACCOUNTCOMPLETION_ERRORISWRONG", 
    "ACCOUNTCOMPLETION_LATER", 
    "ACCOUNTCOMPLETION_REWARDSTITLE", 
    "ACCOUNTCOMPLETION_SUBMIT", 
    "ACCOUNTCOMPLETION_WAITING_QUEUE", 
    "ACCOUNTCOMPLETION_WARNINGSERVERUNAVAILABLE", 
    "ACCOUNTCOMPLETION_WARNINGSERVERUNAVAILABLETIMED", 
    "ALL_ENUM", 
    "BARRACKSEXPANDNOTENOUGHMONEY_CANCEL", 
    "BARRACKSEXPANDNOTENOUGHMONEY_MESSAGE", 
    "BARRACKSEXPANDNOTENOUGHMONEY_SUBMIT", 
    "BARRACKSEXPANDNOTENOUGHMONEY_TITLE", 
    "BARRACKSEXPAND_CANCEL", 
    "BARRACKSEXPAND_MESSAGE", 
    "BARRACKSEXPAND_SUBMIT", 
    "BARRACKSEXPAND_TITLE", 
    "BATTLEROYALE_PREBATTLE_CANCEL", 
    "BATTLEROYALE_PREBATTLE_MESSAGE", 
    "BATTLEROYALE_PREBATTLE_SUBMIT", 
    "BATTLEROYALE_PREBATTLE_TITLE", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_CANCEL", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_MESSAGE", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_SUBMIT", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_TITLE", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_CANCEL", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_MESSAGE", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_SUBMIT", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_TITLE", 
    "BUYCONFIRMATION_CANCEL", 
    "BUYCONFIRMATION_MESSAGE", 
    "BUYCONFIRMATION_MESSAGECOMBINE", 
    "BUYCONFIRMATION_STRINGEQUIPMENT_SUBMIT", 
    "BUYCONFIRMATION_SUBMIT", 
    "BUYCONFIRMATION_TITLE", 
    "BUYINSTALLCONFIRMATION_CANCEL", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_HIGHLIGHTENTEXT", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_POSTFIX", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_PREFIX", 
    "BUYINSTALLCONFIRMATION_MESSAGE", 
    "BUYINSTALLCONFIRMATION_MESSAGECOMBINE", 
    "BUYINSTALLCONFIRMATION_SUBMIT", 
    "BUYINSTALLCONFIRMATION_TITLE", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_CANCEL", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_MESSAGE", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_SUBMIT", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_TITLE", 
    "BUYSLOTCONFIRMATION_CANCEL", 
    "BUYSLOTCONFIRMATION_MESSAGE", 
    "BUYSLOTCONFIRMATION_SUBMIT", 
    "BUYSLOTCONFIRMATION_TITLE", 
    "BUYSLOTNOTENOUGH_CREDITS_CANCEL", 
    "BUYSLOTNOTENOUGH_CREDITS_MESSAGE", 
    "BUYSLOTNOTENOUGH_CREDITS_SUBMIT", 
    "BUYSLOTNOTENOUGH_CREDITS_TITLE", 
    "BUYSLOTNOTENOUGH_GOLD_CANCEL", 
    "BUYSLOTNOTENOUGH_GOLD_MESSAGE", 
    "BUYSLOTNOTENOUGH_GOLD_SUBMIT", 
    "BUYSLOTNOTENOUGH_GOLD_TITLE", 
    "BUYSLOTSHOPCONFIRMATION_CANCEL", 
    "BUYSLOTSHOPCONFIRMATION_MESSAGECOMBINE", 
    "BUYSLOTSHOPCONFIRMATION_SUBMIT", 
    "BUYSLOTSHOPCONFIRMATION_TITLE", 
    "BUYSLOT_HANGARSLOT_HEADER", 
    "BUYVEHICLEWINDOW_AMMOCHECKBOX", 
    "BUYVEHICLEWINDOW_CANCELBTN", 
    "BUYVEHICLEWINDOW_CREWINVEHICLE", 
    "BUYVEHICLEWINDOW_FREERENTSLOT", 
    "BUYVEHICLEWINDOW_FULLAMMO", 
    "BUYVEHICLEWINDOW_NOTEMPTYAMMO", 
    "BUYVEHICLEWINDOW_PRICELABEL", 
    "BUYVEHICLEWINDOW_SLOTCHECKBOX", 
    "BUYVEHICLEWINDOW_SUBMITBTN", 
    "BUYVEHICLEWINDOW_TABS_BUY", 
    "BUYVEHICLEWINDOW_TABS_TRADE", 
    "BUYVEHICLEWINDOW_TANKMENCHECKBOX", 
    "BUYVEHICLEWINDOW_TANKMENLABEL", 
    "BUYVEHICLEWINDOW_TANKMENTOTALLABEL", 
    "BUYVEHICLEWINDOW_TITLE", 
    "BUYVEHICLEWINDOW_TOTALLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_CANCELBTN", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_ERRORMESSAGE", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_QUESTION", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_TITLE", 
    "BUYVEHICLEWINDOW_TRADEIN_INFO_NOVEHICLES", 
    "BUYVEHICLEWINDOW_TRADEIN_INFO_SAVING", 
    "BUYVEHICLEWINDOW_TRADEIN_PRICELABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_STUDYLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_SUBMITBTN", 
    "BUYVEHICLEWINDOW_TRADEIN_TANKMENCHECKBOX", 
    "BUYVEHICLEWINDOW_TRADEIN_TITLE", 
    "BUYVEHICLEWINDOW_TRADEIN_TOTALLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_VEHICLE_CHOOSE", 
    "BUYVEHICLEWINDOW_TRADEIN_WARNING", 
    "BUYVEHICLEWINDOW_TRADEIN_WARNING_CHOOSE", 
    "BUYVEHICLEWINDOW_WARNING", 
    "CHALLENGE_MISSIONS_ACTIVATION_CANCEL", 
    "CHALLENGE_MISSIONS_ACTIVATION_CONFIRM", 
    "CHALLENGE_MISSIONS_ACTIVATION_DESCRIPTION", 
    "CHALLENGE_MISSIONS_ACTIVATION_TITLE", 
    "CHALLENGE_MISSIONS_RESTART_CANCEL", 
    "CHALLENGE_MISSIONS_RESTART_CONFIRM", 
    "CHALLENGE_MISSIONS_RESTART_DESCRIPTION", 
    "CHALLENGE_MISSIONS_RESTART_FREE_TITLE", 
    "CHALLENGE_MISSIONS_RESTART_PAID_TITLE", 
    "CHALLENGE_MISSIONS_SURRENDER_CANCEL", 
    "CHALLENGE_MISSIONS_SURRENDER_CONFIRM", 
    "CHALLENGE_MISSIONS_SURRENDER_DESCRIPTION", 
    "CHALLENGE_MISSIONS_SURRENDER_TITLE", 
    "CHANGEGRAPHICS_CANCEL", 
    "CHANGEGRAPHICS_MESSAGE", 
    "CHANGEGRAPHICS_SUBMIT", 
    "CHANGEGRAPHICS_TITLE", 
    "CHANGEPERIPHERYANDREMEMBER_CANCEL", 
    "CHANGEPERIPHERYANDREMEMBER_MESSAGE", 
    "CHANGEPERIPHERYANDREMEMBER_SUBMIT", 
    "CHANGEPERIPHERYANDREMEMBER_TITLE", 
    "CHANGEPERIPHERY_CANCEL", 
    "CHANGEPERIPHERY_MESSAGE", 
    "CHANGEPERIPHERY_SUBMIT", 
    "CHANGEPERIPHERY_TITLE", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_CANCEL", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_MESSAGE", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_SUBMIT", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_TITLE", 
    "CHANGEROAMINGPERIPHERY_CANCEL", 
    "CHANGEROAMINGPERIPHERY_MESSAGE", 
    "CHANGEROAMINGPERIPHERY_SUBMIT", 
    "CHANGEROAMINGPERIPHERY_TITLE", 
    "CLANCONFIRMJOINING_CANCEL", 
    "CLANCONFIRMJOINING_MESSAGE", 
    "CLANCONFIRMJOINING_MESSAGE_CLANEXIT", 
    "CLANCONFIRMJOINING_MESSAGE_CLANNAME", 
    "CLANCONFIRMJOINING_SUBMIT", 
    "CLANCONFIRMJOINING_TITLE", 
    "CLAN_DATA_NOT_AVAILABLE_CANCEL", 
    "CLAN_DATA_NOT_AVAILABLE_MESSAGE", 
    "CLAN_DATA_NOT_AVAILABLE_TITLE", 
    "COMMON_CANCEL", 
    "COMMON_CONFIRM_CANCEL", 
    "COMMON_CONFIRM_SUBMIT", 
    "COMMON_COST", 
    "COMMON_ERROR_CANCEL", 
    "COMMON_SUBMIT", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_CANCEL", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_SUBMIT", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_TITLE", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_CANCEL", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_MESSAGE", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_SUBMIT", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_TITLE", 
    "CONFIRMBATTLEBOOSTERINSTALL_CANCEL", 
    "CONFIRMBATTLEBOOSTERINSTALL_MESSAGE", 
    "CONFIRMBATTLEBOOSTERINSTALL_SUBMIT", 
    "CONFIRMBATTLEBOOSTERINSTALL_TITLE", 
    "CONFIRMBUYANDINSTALL_CANCEL", 
    "CONFIRMBUYANDINSTALL_DEPOTMESSAGE", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDSTOOLTIP_AMOUNT", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDSTOOLTIP_BODY", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDSTOOLTIP_HEADER", 
    "CONFIRMBUYANDINSTALL_MESSAGE", 
    "CONFIRMBUYANDINSTALL_SELLMESSAGE", 
    "CONFIRMBUYANDINSTALL_SOLDMODULEINFO_COMPATIBLETANKS", 
    "CONFIRMBUYANDINSTALL_SOLDMODULEINFO_DESCRIPTION", 
    "CONFIRMBUYANDINSTALL_SUBMIT", 
    "CONFIRMBUYANDINSTALL_TITLE", 
    "CONFIRMBUY_TITLE", 
    "CONFIRMEQUIPMENTBUYINSTALL_SUBMIT", 
    "CONFIRMEQUIPMENTINSTALL_SUBMIT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_CANCEL", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_EXCHANGENONEEDTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_GOLDNOTENOUGHTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_NEEDGOLDTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_NEEDITEMSSTEPPERTITLE", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_NEEDITEMSTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_SUBMIT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_TITLE", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_CANCEL", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_EXCHANGENONEEDTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_GOLDNOTENOUGHTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_NEEDGOLDTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_NEEDITEMSSTEPPERTITLE", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_NEEDITEMSTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_SUBMIT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_TITLE", 
    "CONFIRMEXCHANGEDIALOG_GOLDITEMSSTEPPERTITLE", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_CANCEL", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_EXCHANGENONEEDTEXT", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_GOLDNOTENOUGHTEXT", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_NEEDGOLDTEXT", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_NEEDITEMSSTEPPERTITLE", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_NEEDITEMSTEXT", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_SUBMIT", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_TITLE", 
    "CONFIRMMODULEDIALOG_COUNTLABEL", 
    "CONFIRMMODULEDIALOG_COUNTLABEL1", 
    "CONFIRMMODULEDIALOG_INVENTORY_TOTALLABEL1", 
    "CONFIRMMODULEDIALOG_PRICELABEL", 
    "CONFIRMMODULEDIALOG_PRICELABEL1", 
    "CONFIRMMODULEDIALOG_REZULTLABEL1", 
    "CONFIRMMODULEDIALOG_SHOP_TOTALLABEL1", 
    "CONFIRMMODULEDIALOG_TOTALLABEL", 
    "CONFIRMUNLOCK_CANCEL", 
    "CONFIRMUNLOCK_CONTENT_CURRENCYBLOCK_TEXT", 
    "CONFIRMUNLOCK_CONTENT_RESEARCHITEM_TEXT", 
    "CONFIRMUNLOCK_ITEM_MESSAGE", 
    "CONFIRMUNLOCK_SUBMIT", 
    "CONFIRMUNLOCK_TITLE", 
    "CONFIRMUNLOCK_VEHICLE_MESSAGE", 
    "CONTROLSWRONGNOTIFICATION", 
    "CONTROLSWRONGNOTIFICATIONSOUNDMODEINVALID_CANCEL", 
    "CONTROLSWRONGNOTIFICATIONSOUNDMODEINVALID_MESSAGE", 
    "CONTROLSWRONGNOTIFICATIONSOUNDMODEINVALID_SUBMIT", 
    "CONTROLSWRONGNOTIFICATIONSOUNDMODEINVALID_TITLE", 
    "CONTROLSWRONGNOTIFICATION_CANCEL", 
    "CONTROLSWRONGNOTIFICATION_MESSAGE", 
    "CONTROLSWRONGNOTIFICATION_SUBMIT", 
    "CONTROLSWRONGNOTIFICATION_TITLE", 
    "CREATEORDERCONFIRMATION_CANCEL", 
    "CREATEORDERCONFIRMATION_SUBMIT", 
    "CREATEORDERCONFIRMATION_TITLE", 
    "CREWBOOKPURCHASE_BTNDISABLEDTOOLTIP", 
    "CREWBOOKPURCHASE_DESCRIPTION_CREW", 
    "CREWBOOKPURCHASE_DESCRIPTION_PERSONAL", 
    "CREWBOOKPURCHASE_PURCHASE", 
    "CREWBOOKPURCHASE_PURCHASE_TITLE", 
    "CUSTOMIZATIONCONFIRMSELL_MESSAGE", 
    "CUSTOMIZATIONCONFIRMSELL_TITLE", 
    "CUSTOMIZATION_APPLYPROJECTIONDECALTOOTHERSEASONS_CANCEL", 
    "CUSTOMIZATION_APPLYPROJECTIONDECALTOOTHERSEASONS_MESSAGE", 
    "CUSTOMIZATION_APPLYPROJECTIONDECALTOOTHERSEASONS_SUBMIT", 
    "CUSTOMIZATION_APPLYPROJECTIONDECALTOOTHERSEASONS_THESE", 
    "CUSTOMIZATION_APPLYPROJECTIONDECALTOOTHERSEASONS_THIS", 
    "CUSTOMIZATION_APPLYPROJECTIONDECALTOOTHERSEASONS_TITLE", 
    "CUSTOMIZATION_BUY_INSTALL_BOUND_MESSAGE", 
    "CUSTOMIZATION_BUY_INSTALL_BOUND_TITLE", 
    "CUSTOMIZATION_CHANGE_INSTALL_BOUND_MESSAGE", 
    "CUSTOMIZATION_CHANGE_INSTALL_BOUND_TITLE", 
    "CUSTOMIZATION_CLOSE_CANCEL", 
    "CUSTOMIZATION_CLOSE_SUBMIT", 
    "CUSTOMIZATION_CLOSE_TITLE", 
    "CUSTOMIZATION_EXITTOSHOP_CANCEL", 
    "CUSTOMIZATION_EXITTOSHOP_SUBMIT", 
    "CUSTOMIZATION_EXITTOSHOP_TITLE", 
    "CUSTOMIZATION_FILTER_CANCEL", 
    "CUSTOMIZATION_FILTER_MESSAGE", 
    "CUSTOMIZATION_FILTER_SUBMIT", 
    "CUSTOMIZATION_FILTER_TITLE", 
    "CUSTOMIZATION_INSTALL_BOUND_CANCEL", 
    "CUSTOMIZATION_INSTALL_BOUND_SUBMIT", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_CANCEL", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_LAST_CANCEL", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_LAST_MESSAGE", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_LAST_SUBMIT", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_LAST_TITLE", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_MESSAGE", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_SUBMIT", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_TITLE", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_TEMPORARY_CANCEL", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_TEMPORARY_MESSAGE", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_TEMPORARY_SUBMIT", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_TEMPORARY_TITLE", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_WILL_BE_DELETED", 
    "CUSTOMIZATION_REMOVE_ELEMENT_CANCEL", 
    "CUSTOMIZATION_REMOVE_ELEMENT_MESSAGE", 
    "CUSTOMIZATION_REMOVE_ELEMENT_SUBMIT", 
    "CUSTOMIZATION_REMOVE_ELEMENT_TITLE", 
    "DAILYQUESTS_DIALOGCONFIRMREROLL_TIMELIMITMSGDAYS", 
    "DAILYQUESTS_DIALOGCONFIRMREROLL_TIMELIMITMSGDAYSHOURS", 
    "DAILYQUESTS_DIALOGCONFIRMREROLL_TIMELIMITMSGHOURS", 
    "DAILYQUESTS_DIALOGCONFIRMREROLL_TIMELIMITMSGHOURSMINS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.clans.clan_helpers.DIALOGS.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.DIALOGS"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.clans.clan_helpers.DIALOGS.vehicleselldialog_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.DIALOGS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.clans.clan_helpers.DeclineInviteCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getInviteDbID", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.DeclineInviteCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.DeclineInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.DeclineInviteCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.DeclineInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.DeclineInviteCtx.getInviteDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.DeclineInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.DeclineInviteCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.DeclineInviteCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.DeclineInviteCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.DeclineInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Social Features and Communication

### gui.clans.clan_helpers.DeclineInvitesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getInviteDbIDs", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.DeclineInvitesCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.DeclineInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.DeclineInvitesCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.DeclineInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.DeclineInvitesCtx.getInviteDbIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.DeclineInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.DeclineInvitesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.DeclineInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.DeclineInvitesCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.DeclineInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Social Features and Communication

### gui.clans.clan_helpers.FileLocalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.FileLocalCache._buildLocalCachePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.FileLocalCache"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.clans.clan_helpers.FileLocalCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.FileLocalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.FileLocalCache._onRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.FileLocalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.FileLocalCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.FileLocalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.FileLocalCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.FileLocalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.FileLocalCache.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.FileLocalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.FileLocalCache.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.FileLocalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.clan_helpers.GetRecommendedClansCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts._BaseSearchClanContext"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.GetRecommendedClansCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.GetRecommendedClansCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.ILobbyContext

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

### gui.clans.clan_helpers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.clans.clan_helpers.IWebController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.clans.clan_helpers.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.clans.clan_helpers.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.clans.clan_helpers.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.clans.clan_helpers.ListPaginator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_request", 
    "canMoveLeft", 
    "canMoveRight", 
    "fini", 
    "getInitialOffset", 
    "getSelectedID", 
    "init", 
    "left", 
    "refresh", 
    "reset", 
    "revertOffset", 
    "right", 
    "setSelectedID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ListPaginator._request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.ListPaginator.canMoveLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ListPaginator.canMoveRight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ListPaginator.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ListPaginator.getInitialOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ListPaginator.getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ListPaginator.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ListPaginator.left

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ListPaginator.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ListPaginator.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ListPaginator.revertOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ListPaginator.right

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.ListPaginator.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.ListPaginator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.PERSONAL_INVITES_COUNT_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

500

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.RATINGS_NOT_FOUND_ERROR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

404

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.clans.clan_helpers.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.clans.clan_helpers.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.clans.clan_helpers.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.clans.clan_helpers.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.clans.clan_helpers.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.clan_helpers.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.clans.clan_helpers.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.clans.clan_helpers.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_helpers.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.clans.clan_helpers.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.clans.clan_helpers.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.clans.clan_helpers.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.clans.clan_helpers.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.clans.clan_helpers.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, File System and Packages, User Interface

### gui.clans.clan_helpers.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, File System and Packages, User Interface

### gui.clans.clan_helpers.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.clans.clan_helpers.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.clans.clan_helpers.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.clans.clan_helpers.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** User Interface, Equipment and Consumables, File System and Packages, Vehicles

### gui.clans.clan_helpers.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.clans.clan_helpers.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_helpers.ResponseCodes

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

### gui.clans.clan_helpers.UsersInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_helpers.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.UsersInfoHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_helpers._RequestData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_RequestData(pattern, offset, count, isReset, isRecommended)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "isRecommended", 
    "isReset", 
    "offset", 
    "pattern"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers._RequestData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers._RequestData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers._RequestData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _RequestData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers._RequestData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers._RequestData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _RequestData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers._RequestData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers._RequestData.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers._RequestData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers._RequestData.isRecommended

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers._RequestData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers._RequestData.isReset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers._RequestData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers._RequestData.offset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers._RequestData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers._RequestData.pattern

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_helpers._RequestData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_helpers.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.clans.clan_helpers.datetime

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.astimezone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tz -> convert to local time in new timezone tz

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### gui.clans.clan_helpers.datetime.combine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

date, time -> datetime with same date and time fields

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.date

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date object with same year, month and day.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp[, tz] -> tz's local time from POSIX timestamp.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[sep] -> string in ISO 8601 format, YYYY-MM-DDTHH:MM:SS[.mmmmmm][+HH:MM].

sep is used to separate the year from the time, and defaults to 'T'.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.now

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[tz] -> new datetime with tz's local day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return datetime with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.strptime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

string, format -> new datetime parsed from a string (like time.strptime()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.time

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time but with tzinfo=None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.timetz

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time and tzinfo.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.utcfromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> UTC datetime from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.utcnow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a new datetime representing UTC day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.datetime.utctimetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return UTC time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_helpers.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.getPlayerName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.getStrongholdBattlesListUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.getStrongholdChangeModeUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.clans.clan_helpers.getStrongholdUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (urlName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.isClansTabReplaceStrongholds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_helpers.showAcceptClanInviteDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.clans.clan_helpers.showClanInviteSystemMsg

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### gui.clans.clan_helpers.sortByFields

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.clans.clan_helpers.DIALOGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.DIALOGS - **DECLARES_METHOD** -> gui.clans.clan_helpers.DIALOGS.all (Runtime class dictionary)
- gui.clans.clan_helpers.DIALOGS - **DECLARES_METHOD** -> gui.clans.clan_helpers.DIALOGS.vehicleselldialog_vehicletype (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getResource (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.clans.clan_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.clans.clan_helpers.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.clans.clan_helpers.CachedValue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.CachedValue - **DECLARES_METHOD** -> gui.clans.clan_helpers.CachedValue.set (Runtime class dictionary)
- gui.clans.clan_helpers.CachedValue - **DECLARES_METHOD** -> gui.clans.clan_helpers.CachedValue.get (Runtime class dictionary)
- gui.clans.clan_helpers.CachedValue - **DECLARES_METHOD** -> gui.clans.clan_helpers.CachedValue.sync (Runtime class dictionary)
- gui.clans.clan_helpers.CachedValue - **DECLARES_METHOD** -> gui.clans.clan_helpers.CachedValue._now (Runtime class dictionary)
- gui.clans.clan_helpers.CachedValue - **DECLARES_METHOD** -> gui.clans.clan_helpers.CachedValue.getCachedValue (Runtime class dictionary)
- gui.clans.clan_helpers.CachedValue - **DECLARES_METHOD** -> gui.clans.clan_helpers.CachedValue.isExpired (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.isoformat (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.ctime (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.replace (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.utctimetuple (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.utcoffset (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.utcnow (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.date (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.now (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.dst (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.astimezone (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.strptime (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.fromtimestamp (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.utcfromtimestamp (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.combine (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.timetuple (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.time (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.timetz (Runtime class dictionary)
- gui.clans.clan_helpers.datetime - **DECLARES_METHOD** -> gui.clans.clan_helpers.datetime.tzname (Runtime class dictionary)
- gui.clans.clan_helpers.CLAN_INVITE_STATES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.clan_helpers.CLAN_INVITE_STATES - **DECLARES_METHOD** -> gui.clans.clan_helpers.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- gui.clans.clan_helpers.DeclineInviteCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.clans.clan_helpers.DeclineInviteCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.DeclineInviteCtx.getRequestType (Runtime class dictionary)
- gui.clans.clan_helpers.DeclineInviteCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.DeclineInviteCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.clans.clan_helpers.DeclineInviteCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.DeclineInviteCtx.getInviteDbID (Runtime class dictionary)
- gui.clans.clan_helpers.DeclineInviteCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.DeclineInviteCtx.getDataObj (Runtime class dictionary)
- gui.clans.clan_helpers.DeclineInviteCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.DeclineInviteCtx.getDefDataObj (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.setChangerName (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.setUserName (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getStatusCode (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getAccountName (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getCreatedAt (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getBattleXpAvg (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getChangerDbID (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getClanDbID (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getUpdatedAt (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.updatedAt (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.setStatusCode (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.message (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getChangerName (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.setInvite (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getStatus (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.createdAt (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.awgExp (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.setSenderName (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.sent (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.status (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.invite (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getSenderDbID (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.personalRating (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.setSender (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.account (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.battlesCount (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getComment (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getChangedBy (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getBattlesCount (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.userName (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getPersonalRating (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.sender (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanInviteWrapper.wins (Runtime property descriptor)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getDbID (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getAccountDbID (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInviteWrapper.getSenderName (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator.reset (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator.getInitialOffset (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator.right (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator._request (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator.canMoveLeft (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator.getSelectedID (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator.refresh (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator.fini (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator.init (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator.canMoveRight (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator.setSelectedID (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator.revertOffset (Runtime class dictionary)
- gui.clans.clan_helpers.ListPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ListPaginator.left (Runtime class dictionary)
- gui.clans.clan_helpers - **IMPORTS** -> gui.clans.formatters (Runtime module namespace reference)
- gui.clans.clan_helpers.ClanCache - **INHERITS** -> helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.clans.clan_helpers.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanCache.set (Runtime class dictionary)
- gui.clans.clan_helpers.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanCache.get (Runtime class dictionary)
- gui.clans.clan_helpers.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanCache.KEYS (Runtime class dictionary)
- gui.clans.clan_helpers.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanCache.clear (Runtime class dictionary)
- gui.clans.clan_helpers.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanCache.write (Runtime class dictionary)
- gui.clans.clan_helpers.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanCache._getCache (Runtime class dictionary)
- gui.clans.clan_helpers.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanCache._setCache (Runtime class dictionary)
- gui.clans.clan_helpers.GetRecommendedClansCtx - **INHERITS** -> gui.wgcg.clan.contexts._BaseSearchClanContext (Runtime class __bases__)
- gui.clans.clan_helpers.GetRecommendedClansCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.GetRecommendedClansCtx.getRequestType (Runtime class dictionary)
- gui.clans.clan_helpers - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.clans.clan_helpers.AccountInvitesCtx - **INHERITS** -> gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.clans.clan_helpers.AccountInvitesCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.AccountInvitesCtx.getStatuses (Runtime class dictionary)
- gui.clans.clan_helpers.AccountInvitesCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.AccountInvitesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.clans.clan_helpers.AccountInvitesCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.AccountInvitesCtx.getAccountDbID (Runtime class dictionary)
- gui.clans.clan_helpers.AccountInvitesCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.AccountInvitesCtx.getRequestType (Runtime class dictionary)
- gui.clans.clan_helpers.AccountInvitesCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.AccountInvitesCtx.getDataObj (Runtime class dictionary)
- gui.clans.clan_helpers.DeclineInvitesCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.clans.clan_helpers.DeclineInvitesCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.DeclineInvitesCtx.getRequestType (Runtime class dictionary)
- gui.clans.clan_helpers.DeclineInvitesCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.DeclineInvitesCtx.getInviteDbIDs (Runtime class dictionary)
- gui.clans.clan_helpers.DeclineInvitesCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.DeclineInvitesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.clans.clan_helpers.DeclineInvitesCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.DeclineInvitesCtx.getDataObj (Runtime class dictionary)
- gui.clans.clan_helpers.DeclineInvitesCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.DeclineInvitesCtx.getDefDataObj (Runtime class dictionary)
- gui.clans.clan_helpers.ResponseCodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.fini (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.clear (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.clans.clan_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.clans.clan_helpers.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.clans.clan_helpers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.clans.clan_helpers.FileLocalCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.FileLocalCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.FileLocalCache._onRead (Runtime class dictionary)
- gui.clans.clan_helpers.FileLocalCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.FileLocalCache.read (Runtime class dictionary)
- gui.clans.clan_helpers.FileLocalCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.FileLocalCache.clear (Runtime class dictionary)
- gui.clans.clan_helpers.FileLocalCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.FileLocalCache.write (Runtime class dictionary)
- gui.clans.clan_helpers.FileLocalCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- gui.clans.clan_helpers.FileLocalCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.FileLocalCache._getCache (Runtime class dictionary)
- gui.clans.clan_helpers.FileLocalCache - **DECLARES_METHOD** -> gui.clans.clan_helpers.FileLocalCache._setCache (Runtime class dictionary)
- gui.clans.clan_helpers - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.clans.clan_helpers.ClanListener - **INHERITS** -> gui.clans.interfaces.IClanListener (Runtime class __bases__)
- gui.clans.clan_helpers.ClanListener - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanListener.startClanListening (Runtime class dictionary)
- gui.clans.clan_helpers.ClanListener - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanListener.stopClanListening (Runtime class dictionary)
- gui.clans.clan_helpers - **IMPORTS** -> gui.clans.interfaces (Runtime module namespace reference)
- gui.clans.clan_helpers.ClanRatingsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.clans.clan_helpers.ClanRatingsCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.clans.clan_helpers.ClanRatingsCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.clans.clan_helpers.ClanRatingsCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanRatingsCtx.getClanIDs (Runtime class dictionary)
- gui.clans.clan_helpers.ClanRatingsCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanRatingsCtx.getDefDataObj (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **INHERITS** -> gui.shared.utils.ListPaginator.ListPaginator (Runtime class __bases__)
- gui.clans.clan_helpers.ClanFinder - **INHERITS** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.setPattern (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder._request (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.canMoveLeft (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.hasSuccessRequest (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.getTotalCount (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.setRecommended (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.getPattern (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.getItemByID (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.requestLastSuccess (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.isSynced (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.getLastStatus (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder._invalidateMapping (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.canMoveRight (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.isRecommended (Runtime class dictionary)
- gui.clans.clan_helpers.ClanFinder - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanFinder.getLastResult (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.invalidate (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.addListener (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.getAccountProfile (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.requestUsers (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.getClanCommonData (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.stop (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.getClanDbID (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.isLoggedOn (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.fini (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.sendRequest (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.login (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.removeListener (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.getLimits (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.isAvailable (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.getClanDossier (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.resyncLogin (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.getWebRequester (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.IWebController.isStarted (Runtime property descriptor)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.start (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.init (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.changeState (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.getStateID (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.onStateUpdated (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.isEnabled (Runtime class dictionary)
- gui.clans.clan_helpers.IWebController - **DECLARES_METHOD** -> gui.clans.clan_helpers.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.clans.clan_helpers.AcceptInviteCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.clans.clan_helpers.AcceptInviteCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.AcceptInviteCtx.getRequestType (Runtime class dictionary)
- gui.clans.clan_helpers.AcceptInviteCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.AcceptInviteCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.clans.clan_helpers.AcceptInviteCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.AcceptInviteCtx.getInviteDbID (Runtime class dictionary)
- gui.clans.clan_helpers.AcceptInviteCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.AcceptInviteCtx.getDataObj (Runtime class dictionary)
- gui.clans.clan_helpers.AcceptInviteCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.AcceptInviteCtx.getDefDataObj (Runtime class dictionary)
- gui.clans.clan_helpers._RequestData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.clan_helpers._RequestData - **DECLARES_METHOD** -> gui.clans.clan_helpers._RequestData._make (Runtime class dictionary)
- gui.clans.clan_helpers._RequestData - **DECLARES_METHOD** -> gui.clans.clan_helpers._RequestData._replace (Runtime class dictionary)
- gui.clans.clan_helpers._RequestData - **DECLARES_METHOD** -> gui.clans.clan_helpers._RequestData._asdict (Runtime class dictionary)
- gui.clans.clan_helpers._RequestData - **DECLARES_PROPERTY** -> gui.clans.clan_helpers._RequestData.offset (Runtime property descriptor)
- gui.clans.clan_helpers._RequestData - **DECLARES_PROPERTY** -> gui.clans.clan_helpers._RequestData.isReset (Runtime property descriptor)
- gui.clans.clan_helpers._RequestData - **DECLARES_PROPERTY** -> gui.clans.clan_helpers._RequestData.count (Runtime property descriptor)
- gui.clans.clan_helpers._RequestData - **DECLARES_PROPERTY** -> gui.clans.clan_helpers._RequestData.pattern (Runtime property descriptor)
- gui.clans.clan_helpers._RequestData - **DECLARES_PROPERTY** -> gui.clans.clan_helpers._RequestData.isRecommended (Runtime property descriptor)
- gui.clans.clan_helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.clans.clan_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.clans.clan_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.clans.clan_helpers.I18nConfirmDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.clans.clan_helpers - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.clans.clan_helpers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.clans.clan_helpers.ClansInfoCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.clans.clan_helpers.ClansInfoCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClansInfoCtx.getRequestType (Runtime class dictionary)
- gui.clans.clan_helpers.ClansInfoCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClansInfoCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.clans.clan_helpers.ClansInfoCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClansInfoCtx.getDataObj (Runtime class dictionary)
- gui.clans.clan_helpers.ClansInfoCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClansInfoCtx.getFields (Runtime class dictionary)
- gui.clans.clan_helpers.ClansInfoCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClansInfoCtx.getClanIDs (Runtime class dictionary)
- gui.clans.clan_helpers.ClansInfoCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClansInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.clans.clan_helpers.SearchClansCtx - **INHERITS** -> gui.wgcg.clan.contexts._BaseSearchClanContext (Runtime class __bases__)
- gui.clans.clan_helpers.SearchClansCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.SearchClansCtx.getRequestType (Runtime class dictionary)
- gui.clans.clan_helpers.SearchClansCtx - **DECLARES_METHOD** -> gui.clans.clan_helpers.SearchClansCtx.getSearchCriteria (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ISettingsCore.isReady (Runtime property descriptor)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.applySetting (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.fini (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.packSettings (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.clear (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.init (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.getSetting (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ISettingsCore.storages (Runtime property descriptor)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ISettingsCore.options (Runtime property descriptor)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.applySettings (Runtime class dictionary)
- gui.clans.clan_helpers.ISettingsCore - **DECLARES_METHOD** -> gui.clans.clan_helpers.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.clans.clan_helpers.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_helpers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.clans.clan_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_helpers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.clans.clan_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_helpers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.clans.clan_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_helpers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.clans.clan_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_helpers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.clans.clan_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_helpers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.clans.clan_helpers - **IMPORTS** -> gui.clans.items (Runtime module namespace reference)
- gui.clans.clan_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.clanRatings (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.clanName (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getCreatedAt (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getBattleXpAvg (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getChangerDbID (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getClanMotto (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getClanDbID (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getUpdatedAt (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.updatedAt (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.message (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getLeaderDbID (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.setInvite (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getStatus (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.createdAt (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.awgExp (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.setSenderName (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.isClanActive (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getClanFullName (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.status (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.invite (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.clanInfo (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.personalRating (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getClanName (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getClanAbbrev (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.battlesCount (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getComment (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getChangedBy (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getBattlesCount (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getPersonalRating (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.wins (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.sent (Runtime property descriptor)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getDbID (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInviteWrapper.getSenderName (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **INHERITS** -> gui.shared.utils.ListPaginator.ListPaginator (Runtime class __bases__)
- gui.clans.clan_helpers.ClanInvitesPaginator - **INHERITS** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.sort (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator._ClanInvitesPaginator__updateInvite (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator._ClanInvitesPaginator__rebuildMapping (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator._request (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator._ClanInvitesPaginator__sendRequest (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator._ClanInvitesPaginator__getSlice (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.accept (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.onUserNamesReceived (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.getTotalCount (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.getLastSort (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.isSynced (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.getInviteByDbID (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator._ClanInvitesPaginator__requestInvites (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.getUserName (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.decline (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.markAsUnSynced (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.isInProgress (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator._ClanInvitesPaginator__checkUserName (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.getLastResult (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.refresh (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.getLastStatus (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.getStatuses (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.canMoveRight (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.canMoveLeft (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.resend (Runtime class dictionary)
- gui.clans.clan_helpers.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanInvitesPaginator.setStatuses (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **INHERITS** -> gui.shared.utils.ListPaginator.ListPaginator (Runtime class __bases__)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **INHERITS** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.sort (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator._request (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.decline (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.canMoveLeft (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__getSlice (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__requestInvites (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__rebuildMapping (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.accept (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.onUserNamesReceived (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.getTotalCount (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.getLastSort (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.isSynced (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.getInviteByDbID (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.getLastResult (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.declineList (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.markAsUnSynced (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.isInProgress (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__sendADListRequest (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__sendADRequest (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.refresh (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.getLastStatus (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.getStatuses (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.canMoveRight (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__updateInvitesStatus (Runtime class dictionary)
- gui.clans.clan_helpers.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.clans.clan_helpers.ClanPersonalInvitesPaginator.setStatuses (Runtime class dictionary)
- gui.clans.clan_helpers - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.clans.clan_helpers - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)