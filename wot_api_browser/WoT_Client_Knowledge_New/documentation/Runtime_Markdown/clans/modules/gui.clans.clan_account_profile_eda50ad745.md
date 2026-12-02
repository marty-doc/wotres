# gui.clans.clan_account_profile

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.clan_account_profile
- **Objects:** 123
- **Updated:** 2026-12-02 11:04:48

## Objects

### gui.clans.clan_account_profile

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/clan_account_profile.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "CLAN_INVITE_STATES", 
    "CONST_CONTAINER", 
    "CachedValue", 
    "ClanAccountProfile", 
    "ClanCache", 
    "ClanMemberPermissions", 
    "DefaultClanMemberPermissions", 
    "GetClanInfoCtx", 
    "IClanNotificationController", 
    "IItemsCache", 
    "INVITE_LIMITS_LIFE_TIME", 
    "LOG_DEBUG", 
    "MyClanAccountProfile", 
    "ResponseCodes", 
    "SYNC_KEYS", 
    "WGNC_DATA_PROXY_TYPE", 
    "WebRequestDataType", 
    "_CACHE_KEYS", 
    "_ClanInfo", 
    "adisp_process", 
    "clans_fmts", 
    "defaultdict", 
    "dependency", 
    "getAccountDatabaseID", 
    "isInClanEnterCooldown", 
    "namedtuple", 
    "passCensor", 
    "showClanJoinAward", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.CLAN_INVITE_STATES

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

### gui.clans.clan_account_profile.CLAN_INVITE_STATES.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CLAN_INVITE_STATES"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_account_profile.CONST_CONTAINER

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

### gui.clans.clan_account_profile.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.CachedValue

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

### gui.clans.clan_account_profile.CachedValue._now

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.CachedValue.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.CachedValue.getCachedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.CachedValue.isExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.CachedValue.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CachedValue"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.CachedValue.sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.CachedValue"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_ClanAccountProfile__changeInvitesState", 
    "_ClanAccountProfile__changeWebInfo", 
    "_ClanAccountProfile__removeInvites", 
    "_getClanInfoValue", 
    "_notificationCtrl", 
    "_resyncBwInfo", 
    "fini", 
    "getApplicationsCount", 
    "getClanAbbrev", 
    "getClanCooldownTill", 
    "getClanDbID", 
    "getClanDossier", 
    "getClanFullName", 
    "getClanName", 
    "getDbID", 
    "getInvitesCount", 
    "getJoinedAt", 
    "getMyClanPermissions", 
    "getPermissions", 
    "getRole", 
    "getRoleUserString", 
    "hasClanInvite", 
    "isClanApplicationSent", 
    "isInClan", 
    "isInClanEnterCooldown", 
    "isInvitesLimitReached", 
    "isSynced", 
    "processClanCache", 
    "processClanMembersListChange", 
    "processRequestResponse", 
    "processWgncNotification", 
    "resync", 
    "resyncApps", 
    "resyncBwInfo", 
    "resyncInvites", 
    "resyncWebClanInfo", 
    "updateClanCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile._ClanAccountProfile__changeInvitesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invites, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_account_profile.ClanAccountProfile._ClanAccountProfile__changeWebInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, value, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile._ClanAccountProfile__removeInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invites)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_account_profile.ClanAccountProfile._getClanInfoValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile._resyncBwInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.getApplicationsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.getClanCooldownTill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.getClanFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.getClanName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.getDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.getInvitesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_account_profile.ClanAccountProfile.getJoinedAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.getMyClanPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanAccountProfile.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanAccountProfile.getRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.getRoleUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.hasClanInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_account_profile.ClanAccountProfile.isClanApplicationSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.isInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.isInClanEnterCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.isInvitesLimitReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_account_profile.ClanAccountProfile.isSynced

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.processClanCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.clans.clan_account_profile.ClanAccountProfile.processClanMembersListChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.clans.clan_account_profile.ClanAccountProfile.processRequestResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_account_profile.ClanAccountProfile.processWgncNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### gui.clans.clan_account_profile.ClanAccountProfile.resync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.resyncApps

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.resyncBwInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.resyncInvites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_account_profile.ClanAccountProfile.resyncWebClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanAccountProfile.updateClanCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanCache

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

### gui.clans.clan_account_profile.ClanCache.KEYS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanCache.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanCache.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanCache.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ClanMemberPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_ClanMemberPermissions__checkFlags", 
    "canAcceptInvite", 
    "canActivateReserves", 
    "canChangeCommander", 
    "canChangeRole", 
    "canChangeSettings", 
    "canDeclineInvite", 
    "canEditRecruiterProfile", 
    "canExchangeMoney", 
    "canHandleClanInvites", 
    "canRemoveClan", 
    "canRemoveMembers", 
    "canRevokeApplication", 
    "canSeeClans", 
    "canSendApplication", 
    "canTrade", 
    "isValidAccountType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions._ClanMemberPermissions__checkFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canActivateReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canChangeCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.clan_account_profile.ClanMemberPermissions.canChangeRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canChangeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.clans.clan_account_profile.ClanMemberPermissions.canDeclineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canEditRecruiterProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canExchangeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canHandleClanInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canRemoveClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canRemoveMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canRevokeApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canSeeClans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canSendApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.canTrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.ClanMemberPermissions.isValidAccountType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.DefaultClanMemberPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.clans.restrictions.ClanMemberPermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.clan_account_profile.GetClanInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.AccountsInfoCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.GetClanInfoCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.GetClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.GetClanInfoCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.GetClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.GetClanInfoCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.GetClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.IClanNotificationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCounters", 
    "resetCounters", 
    "setCounters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_account_profile.IClanNotificationController.getCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.IClanNotificationController.resetCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.IClanNotificationController.setCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_account_profile.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.INVITE_LIMITS_LIFE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

300

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_account_profile.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.clans.clan_account_profile.MyClanAccountProfile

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.MyClanAccountProfile.resyncBwInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.MyClanAccountProfile"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.ResponseCodes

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

### gui.clans.clan_account_profile.SYNC_KEYS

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

### gui.clans.clan_account_profile.WGNC_DATA_PROXY_TYPE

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

### gui.clans.clan_account_profile.WebRequestDataType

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

### gui.clans.clan_account_profile._CACHE_KEYS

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

### gui.clans.clan_account_profile._ClanInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ClanInfo(clanName, clanAbbrev, chatChannelDBID, memberFlags, enteringTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chatChannelDBID", 
    "clanAbbrev", 
    "clanName", 
    "enteringTime", 
    "memberFlags"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_account_profile._ClanInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile._ClanInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ClanInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile._ClanInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ClanInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile._ClanInfo.chatChannelDBID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.clan_account_profile._ClanInfo.clanAbbrev

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile._ClanInfo.clanName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile._ClanInfo.enteringTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile._ClanInfo.memberFlags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.clans.clan_account_profile.defaultdict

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

### gui.clans.clan_account_profile.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_account_profile.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.getAccountDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.isInClanEnterCooldown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanCooldownTill)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.passCensor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_account_profile.showClanJoinAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanAbbrev, clanName, clanDbID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.clans.clan_account_profile.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.clans.clan_account_profile.defaultdict - **DECLARES_METHOD** -> gui.clans.clan_account_profile.defaultdict.copy (Runtime class dictionary)
- gui.clans.clan_account_profile._CACHE_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.clan_account_profile.ClanAccountProfile - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile._ClanAccountProfile__removeInvites (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile._resyncBwInfo (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getClanDbID (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.fini (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.resync (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.isInClan (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.processRequestResponse (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.processClanMembersListChange (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile._ClanAccountProfile__changeInvitesState (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile._ClanAccountProfile__changeWebInfo (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getClanCooldownTill (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getApplicationsCount (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getClanFullName (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getRole (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.resyncWebClanInfo (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.hasClanInvite (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.isClanApplicationSent (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getPermissions (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getClanAbbrev (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.resyncApps (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.isInvitesLimitReached (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getRoleUserString (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.resyncInvites (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.processWgncNotification (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getClanName (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.isInClanEnterCooldown (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getClanDossier (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getMyClanPermissions (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.processClanCache (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.updateClanCache (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.isSynced (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.resyncBwInfo (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getDbID (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile._getClanInfoValue (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getJoinedAt (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanAccountProfile.getInvitesCount (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canRemoveClan (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions._ClanMemberPermissions__checkFlags (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canSendApplication (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canAcceptInvite (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canRemoveMembers (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canChangeCommander (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canChangeSettings (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canHandleClanInvites (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canTrade (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canExchangeMoney (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.isValidAccountType (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canRevokeApplication (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canDeclineInvite (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canActivateReserves (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canChangeRole (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canEditRecruiterProfile (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanMemberPermissions.canSeeClans (Runtime class dictionary)
- gui.clans.clan_account_profile.CachedValue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_account_profile.CachedValue - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CachedValue.set (Runtime class dictionary)
- gui.clans.clan_account_profile.CachedValue - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CachedValue.get (Runtime class dictionary)
- gui.clans.clan_account_profile.CachedValue - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CachedValue.sync (Runtime class dictionary)
- gui.clans.clan_account_profile.CachedValue - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CachedValue._now (Runtime class dictionary)
- gui.clans.clan_account_profile.CachedValue - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CachedValue.getCachedValue (Runtime class dictionary)
- gui.clans.clan_account_profile.CachedValue - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CachedValue.isExpired (Runtime class dictionary)
- gui.clans.clan_account_profile.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_account_profile.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.clans.clan_account_profile.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.clans.clan_account_profile.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.clans.clan_account_profile.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.clans.clan_account_profile.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.clans.clan_account_profile.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.clans.clan_account_profile.CLAN_INVITE_STATES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.clan_account_profile.CLAN_INVITE_STATES - **DECLARES_METHOD** -> gui.clans.clan_account_profile.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- gui.clans.clan_account_profile.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.clans.clan_account_profile.IItemsCache - **DECLARES_PROPERTY** -> gui.clans.clan_account_profile.IItemsCache.waitForSync (Runtime property descriptor)
- gui.clans.clan_account_profile.IItemsCache - **DECLARES_PROPERTY** -> gui.clans.clan_account_profile.IItemsCache.items (Runtime property descriptor)
- gui.clans.clan_account_profile.IItemsCache - **DECLARES_PROPERTY** -> gui.clans.clan_account_profile.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.clans.clan_account_profile.IItemsCache - **DECLARES_METHOD** -> gui.clans.clan_account_profile.IItemsCache.update (Runtime class dictionary)
- gui.clans.clan_account_profile.IItemsCache - **DECLARES_METHOD** -> gui.clans.clan_account_profile.IItemsCache.fini (Runtime class dictionary)
- gui.clans.clan_account_profile.IItemsCache - **DECLARES_METHOD** -> gui.clans.clan_account_profile.IItemsCache.init (Runtime class dictionary)
- gui.clans.clan_account_profile.IItemsCache - **DECLARES_METHOD** -> gui.clans.clan_account_profile.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.clans.clan_account_profile.DefaultClanMemberPermissions - **INHERITS** -> gui.clans.restrictions.ClanMemberPermissions (Runtime class __bases__)
- gui.clans.clan_account_profile.ClanCache - **INHERITS** -> helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.clans.clan_account_profile.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanCache.set (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanCache.get (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanCache.KEYS (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanCache.clear (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanCache.write (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanCache._getCache (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanCache - **DECLARES_METHOD** -> gui.clans.clan_account_profile.ClanCache._setCache (Runtime class dictionary)
- gui.clans.clan_account_profile - **IMPORTS** -> gui.clans.formatters (Runtime module namespace reference)
- gui.clans.clan_account_profile._ClanInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.clan_account_profile._ClanInfo - **DECLARES_PROPERTY** -> gui.clans.clan_account_profile._ClanInfo.clanName (Runtime property descriptor)
- gui.clans.clan_account_profile._ClanInfo - **DECLARES_METHOD** -> gui.clans.clan_account_profile._ClanInfo._make (Runtime class dictionary)
- gui.clans.clan_account_profile._ClanInfo - **DECLARES_METHOD** -> gui.clans.clan_account_profile._ClanInfo._replace (Runtime class dictionary)
- gui.clans.clan_account_profile._ClanInfo - **DECLARES_METHOD** -> gui.clans.clan_account_profile._ClanInfo._asdict (Runtime class dictionary)
- gui.clans.clan_account_profile._ClanInfo - **DECLARES_PROPERTY** -> gui.clans.clan_account_profile._ClanInfo.enteringTime (Runtime property descriptor)
- gui.clans.clan_account_profile._ClanInfo - **DECLARES_PROPERTY** -> gui.clans.clan_account_profile._ClanInfo.chatChannelDBID (Runtime property descriptor)
- gui.clans.clan_account_profile._ClanInfo - **DECLARES_PROPERTY** -> gui.clans.clan_account_profile._ClanInfo.clanAbbrev (Runtime property descriptor)
- gui.clans.clan_account_profile._ClanInfo - **DECLARES_PROPERTY** -> gui.clans.clan_account_profile._ClanInfo.memberFlags (Runtime property descriptor)
- gui.clans.clan_account_profile.ResponseCodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_account_profile.GetClanInfoCtx - **INHERITS** -> gui.wgcg.clan.contexts.AccountsInfoCtx (Runtime class __bases__)
- gui.clans.clan_account_profile.GetClanInfoCtx - **DECLARES_METHOD** -> gui.clans.clan_account_profile.GetClanInfoCtx.isCaching (Runtime class dictionary)
- gui.clans.clan_account_profile.GetClanInfoCtx - **DECLARES_METHOD** -> gui.clans.clan_account_profile.GetClanInfoCtx.getDataObj (Runtime class dictionary)
- gui.clans.clan_account_profile.GetClanInfoCtx - **DECLARES_METHOD** -> gui.clans.clan_account_profile.GetClanInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.clans.clan_account_profile.IClanNotificationController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.clans.clan_account_profile.IClanNotificationController - **DECLARES_METHOD** -> gui.clans.clan_account_profile.IClanNotificationController.getCounters (Runtime class dictionary)
- gui.clans.clan_account_profile.IClanNotificationController - **DECLARES_METHOD** -> gui.clans.clan_account_profile.IClanNotificationController.setCounters (Runtime class dictionary)
- gui.clans.clan_account_profile.IClanNotificationController - **DECLARES_METHOD** -> gui.clans.clan_account_profile.IClanNotificationController.resetCounters (Runtime class dictionary)
- gui.clans.clan_account_profile.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.clan_account_profile - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.clans.clan_account_profile - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.clans.clan_account_profile.WGNC_DATA_PROXY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_account_profile.MyClanAccountProfile - **INHERITS** -> gui.clans.clan_account_profile.ClanAccountProfile (Runtime class __bases__)
- gui.clans.clan_account_profile.MyClanAccountProfile - **DECLARES_METHOD** -> gui.clans.clan_account_profile.MyClanAccountProfile.resyncBwInfo (Runtime class dictionary)
- gui.clans.clan_account_profile.SYNC_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)