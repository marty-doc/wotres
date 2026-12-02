# gui.clans.items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.items
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:50

## Objects

### gui.clans.items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "AccountClanData", 
    "AccountClanRatingsData", 
    "Building", 
    "BuildingStats", 
    "CLAN_INVITE_STATES", 
    "CLAN_INVITE_STATES_SORT_RULES", 
    "ClanADInviteData", 
    "ClanCommonData", 
    "ClanCreateInviteData", 
    "ClanExtInfoData", 
    "ClanFavouriteAttrs", 
    "ClanGlobalMapStatsData", 
    "ClanInviteData", 
    "ClanInviteWrapper", 
    "ClanMemberData", 
    "ClanPersonalInviteWrapper", 
    "ClanProvinceData", 
    "ClanRatingsData", 
    "ClanSearchData", 
    "ClanStrongholdInfoData", 
    "DefClanStrongholdInfoData", 
    "FieldsCheckerMixin", 
    "GlobalMapFrontInfoData", 
    "HofAttrs", 
    "LOG_WARNING", 
    "MAX_CLAN_MEMBERS_COUNT", 
    "ONE_DAY", 
    "StrongholdStatisticsData", 
    "_AccountClanData", 
    "_AccountClanRatingsData", 
    "_ClanADInviteData", 
    "_ClanCreateInviteData", 
    "_ClanExtInfoData", 
    "_ClanExtInfoDataCritical", 
    "_ClanFavouriteAttrs", 
    "_ClanGlobalMapStatsData", 
    "_ClanInviteData", 
    "_ClanMemberData", 
    "_ClanProvinceData", 
    "_ClanRatingsData", 
    "_ClanRatingsDataCriticalFields", 
    "_ClanSearchData", 
    "_ClanSearchDataCriticalFields", 
    "_ClanStrongholdInfoData", 
    "_GlobalMapFrontInfoData", 
    "_HofAttrs", 
    "_StrongholdStatisticsData", 
    "_defDateTime", 
    "backport", 
    "clans_fmts", 
    "conditionFormatter", 
    "datetime", 
    "fmtDelegat", 
    "fmtUnavailableValue", 
    "fmtZeroDivisionValue", 
    "formatString", 
    "g_preDefinedHosts", 
    "getEfficiency", 
    "getTimeDeltaTillNow", 
    "getTimestamp", 
    "int2roman", 
    "isValueAvailable", 
    "makeTupleByDict", 
    "namedtuple", 
    "passCensor", 
    "simpleFormatter", 
    "time_utils", 
    "toPercents"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.AccountClanRatingsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getAccountDbID", 
    "getBattleXpAvg", 
    "getBattlesCount", 
    "getBattlesPerformanceAvg", 
    "getGlobalRating", 
    "getXp"
  ], 
  "bases": [
    "gui.clans.items._AccountClanRatingsData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.AccountClanRatingsData.getAccountDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.AccountClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.AccountClanRatingsData.getBattleXpAvg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.AccountClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.AccountClanRatingsData.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.AccountClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.AccountClanRatingsData.getBattlesPerformanceAvg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.AccountClanRatingsData"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.AccountClanRatingsData.getGlobalRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.AccountClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.AccountClanRatingsData.getXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.AccountClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.Building

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Building(type, direction, level, position)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "direction", 
    "level", 
    "position", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.Building._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.Building"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.Building._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Building object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.Building"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.Building._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Building object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.Building"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.Building.direction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.Building"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.Building.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.Building"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.Building.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.Building"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.Building.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.Building"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.CLAN_INVITE_STATES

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

### gui.clans.items.CLAN_INVITE_STATES.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.CLAN_INVITE_STATES"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanADInviteData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getAccountDbID", 
    "getClanDbID", 
    "getDbID", 
    "getTransactionID"
  ], 
  "bases": [
    "gui.clans.items._ClanADInviteData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanADInviteData.getAccountDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanADInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanADInviteData.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanADInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanADInviteData.getDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanADInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanADInviteData.getTransactionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanADInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Store and Purchases

### gui.clans.items.ClanFavouriteAttrs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getFavoritePrimetime", 
    "getFavouriteArena10", 
    "getFavouriteArena6", 
    "getFavouriteArena8"
  ], 
  "bases": [
    "gui.clans.items._ClanFavouriteAttrs", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanFavouriteAttrs.getFavoritePrimetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanFavouriteAttrs"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanFavouriteAttrs.getFavouriteArena10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanFavouriteAttrs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanFavouriteAttrs.getFavouriteArena6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanFavouriteAttrs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanFavouriteAttrs.getFavouriteArena8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanFavouriteAttrs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanInviteData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "fromClanApplicationItem", 
    "fromClanCreateInviteData", 
    "fromClanInviteItem", 
    "getAccountDbID", 
    "getChangedBy", 
    "getChangerDbID", 
    "getClanDbID", 
    "getComment", 
    "getCreatedAt", 
    "getDbID", 
    "getSenderDbID", 
    "getStatus", 
    "getUpdatedAt", 
    "isActive"
  ], 
  "bases": [
    "gui.clans.items._ClanInviteData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.fromClanApplicationItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.fromClanCreateInviteData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.fromClanInviteItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.getAccountDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.getChangedBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.getChangerDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.getCreatedAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.getDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.getSenderDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.getUpdatedAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteData.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper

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

### gui.clans.items.ClanInviteWrapper.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.awgExp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.createdAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getAccountDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getAccountName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getBattleXpAvg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getBattlesPerformanceAvg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanInviteWrapper.getChangedBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getChangerDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getChangerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getCreatedAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getPersonalRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getSenderDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getSenderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getStatusCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.getUpdatedAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.invite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.message

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.personalRating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.sender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.sent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.setChangerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.setInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.setSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sender)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.setSenderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.setStatusCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.updatedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanInviteWrapper.wins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items.ClanProvinceData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "getArenaId", 
    "getArenaName", 
    "getFrontLevel", 
    "getFrontLocalizedName", 
    "getPeripheryID", 
    "getPeripheryName", 
    "getPillageCooldown", 
    "getPillageEndDatetime", 
    "getPrimeTime", 
    "getProvinceLocalizedName", 
    "getRevenue", 
    "getTurnsOwned", 
    "getUserPrimeTime", 
    "isHqConnected"
  ], 
  "bases": [
    "gui.clans.items._ClanProvinceData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getArenaId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getArenaName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getFrontLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getFrontLocalizedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getPeripheryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getPillageCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getPillageEndDatetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getProvinceLocalizedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getRevenue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getTurnsOwned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.getUserPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanProvinceData.isHqConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanProvinceData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_getCriticalFields", 
    "getBattlesCountAvg", 
    "getBattlesPerformanceAvg", 
    "getClanDbID", 
    "getEfficiency", 
    "getEloRating10", 
    "getEloRating8", 
    "getGlobalMapBattlesFor28Days", 
    "getGlobalMapEloRating10", 
    "getGlobalMapEloRating6", 
    "getGlobalMapEloRating8", 
    "getGlobalMapEloRatingRank10", 
    "getGlobalMapEloRatingRank6", 
    "getGlobalMapEloRatingRank8", 
    "getWinsRatioAvg", 
    "hasFortRating", 
    "isActive", 
    "isBattlesOutdated", 
    "isGlobalMapOutdated", 
    "isSortiesOutdated"
  ], 
  "bases": [
    "gui.clans.items.ClanRatingsData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData._getCriticalFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getBattlesCountAvg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getBattlesPerformanceAvg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getEloRating10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getEloRating8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getGlobalMapBattlesFor28Days

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getGlobalMapEloRating10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getGlobalMapEloRating6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getGlobalMapEloRating8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getGlobalMapEloRatingRank10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getGlobalMapEloRatingRank6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getGlobalMapEloRatingRank8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.getWinsRatioAvg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.hasFortRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.isBattlesOutdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.isGlobalMapOutdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanRatingsData.isSortiesOutdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanSearchData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getCriticalFields", 
    "canAcceptsJoinRequests", 
    "getBattleXpAvg", 
    "getBattlesCount", 
    "getBattlesPerformanceAvg", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanFullName", 
    "getClanMotto", 
    "getClanName", 
    "getCreationDate", 
    "getLeaderDbID", 
    "getMembersCount", 
    "getPersonalRating", 
    "isClanActive", 
    "isValid"
  ], 
  "bases": [
    "gui.clans.items._ClanSearchData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanSearchData.getBattleXpAvg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanSearchData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanSearchData.getClanMotto

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "getAttacksCount", 
    "getBuildings", 
    "getDefenceBattlesCount", 
    "getDefenceCapturedEnemyBuildingsCount", 
    "getDefenceCapturedResourcesCount", 
    "getDefenceCombatsCount", 
    "getDefenceEnemyBaseCapturesPointsCount", 
    "getDefenceHour", 
    "getDefenceLostOwnBuildingsCount", 
    "getDefenceLostResourcesCount", 
    "getDefencesCount", 
    "getFbBattlesCount10", 
    "getFbBattlesCount8", 
    "getLevel", 
    "getSortieAbsoluteBattlesCount", 
    "getSortieAbsoluteResourcesCount", 
    "getSortieBattlesCount", 
    "getSortieChampionBattlesCount", 
    "getSortieChampionResourcesCount", 
    "getSortieLossesCount", 
    "getSortieMiddleBattlesCount", 
    "getSortieMiddleResourcesCount", 
    "getSortieWinsCount", 
    "getSuccessAttacksCount", 
    "getSuccessDefencesCount", 
    "hasFort", 
    "isDefenceModeActivated"
  ], 
  "bases": [
    "gui.clans.items.ClanStrongholdData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getAttacksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getBuildings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getDefenceBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getDefenceCapturedEnemyBuildingsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getDefenceCapturedResourcesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getDefenceCombatsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getDefenceEnemyBaseCapturesPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getDefenceHour

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getDefenceLostOwnBuildingsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getDefenceLostResourcesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getDefencesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getFbBattlesCount10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getFbBattlesCount8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getSortieAbsoluteBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getSortieAbsoluteResourcesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getSortieBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getSortieChampionBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getSortieChampionResourcesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getSortieLossesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getSortieMiddleBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getSortieMiddleResourcesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getSortieWinsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getSuccessAttacksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.getSuccessDefencesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.hasFort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.ClanStrongholdInfoData.isDefenceModeActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.clans.items.DefClanStrongholdInfoData

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    {
      "name": "buildings", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "defence_attack_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_success_attack_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_battles_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_capture_enemy_building_total_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_combat_wins", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_defence_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_success_defence_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_enemy_base_capture_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_loss_own_building_total_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_resource_capture_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_resource_loss_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_absolute_battles_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_battles_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_champion_battles_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_fort_resource_in_middle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_fort_resource_in_champion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_fort_resource_in_absolute", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_middle_battles_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_wins", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_losses", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "total_resource_amount", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_defence_efficiency", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_attack_efficiency", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "fb_battles_count_8", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "fb_battles_count_10", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_mode_is_activated", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "defence_hour", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.clans.items.ClanStrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.FieldsCheckerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCriticalFields", 
    "isFieldValid", 
    "isValid", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.FieldsCheckerMixin._getCriticalFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.FieldsCheckerMixin"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.clans.items.FieldsCheckerMixin.isFieldValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.FieldsCheckerMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.FieldsCheckerMixin.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.FieldsCheckerMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.FieldsCheckerMixin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.FieldsCheckerMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.clans.items.StrongholdStatisticsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getElo10", 
    "getElo6", 
    "getElo8", 
    "getFortBattlesIn28Days", 
    "getLeagues", 
    "getSortiesIn28Days", 
    "getStrongholdLevel", 
    "hasFortBattles", 
    "hasSorties"
  ], 
  "bases": [
    "gui.clans.items.ClanStrongholdData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items.StrongholdStatisticsData.getElo10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items.StrongholdStatisticsData.getElo6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items.StrongholdStatisticsData.getElo8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items.StrongholdStatisticsData.getFortBattlesIn28Days

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.StrongholdStatisticsData.getLeagues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items.StrongholdStatisticsData.getSortiesIn28Days

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items.StrongholdStatisticsData.getStrongholdLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items.StrongholdStatisticsData.hasFortBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items.StrongholdStatisticsData.hasSorties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items._AccountClanRatingsData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_AccountClanRatingsData(account_id, global_rating, battle_avg_xp, battles_count, battle_avg_performance, xp_amount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "account_id", 
    "battle_avg_performance", 
    "battle_avg_xp", 
    "battles_count", 
    "global_rating", 
    "xp_amount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._AccountClanRatingsData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._AccountClanRatingsData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _AccountClanRatingsData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._AccountClanRatingsData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _AccountClanRatingsData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._AccountClanRatingsData.account_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._AccountClanRatingsData.battle_avg_performance

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._AccountClanRatingsData.battle_avg_xp

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._AccountClanRatingsData.battles_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._AccountClanRatingsData.global_rating

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._AccountClanRatingsData.xp_amount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanADInviteData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ClanADInviteData(id, transaction_id, clan_id, account_id)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "account_id", 
    "clan_id", 
    "id", 
    "transaction_id"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Store and Purchases

### gui.clans.items._ClanADInviteData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanADInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanADInviteData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ClanADInviteData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanADInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanADInviteData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ClanADInviteData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanADInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanADInviteData.account_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanADInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanADInviteData.clan_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanADInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanADInviteData.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanADInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanADInviteData.transaction_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanADInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Store and Purchases

### gui.clans.items._ClanCreateInviteData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ClanCreateInviteData(clan_id, id, account_id)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "account_id", 
    "clan_id", 
    "id"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanCreateInviteData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanCreateInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanCreateInviteData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ClanCreateInviteData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanCreateInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanCreateInviteData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ClanCreateInviteData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanCreateInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanCreateInviteData.account_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanCreateInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanCreateInviteData.clan_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanCreateInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanCreateInviteData.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanCreateInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanExtInfoData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ClanExtInfoData(name, tag, motto, members_count, created_at, leader_id, treasury, accepts_join_requests, clan_id)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accepts_join_requests", 
    "clan_id", 
    "created_at", 
    "leader_id", 
    "members_count", 
    "motto", 
    "name", 
    "tag", 
    "treasury"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.items._ClanExtInfoData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanExtInfoData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ClanExtInfoData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanExtInfoData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ClanExtInfoData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanExtInfoData.accepts_join_requests

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.items._ClanExtInfoData.clan_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanExtInfoData.created_at

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanExtInfoData.leader_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanExtInfoData.members_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanExtInfoData.motto

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanExtInfoData.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanExtInfoData.tag

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanExtInfoData.treasury

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanFavouriteAttrs

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ClanFavouriteAttrs(clan_id, favorite_arena_6, favorite_arena_8, favorite_arena_10, favorite_primetime, favorite_arenas)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "clan_id", 
    "favorite_arena_10", 
    "favorite_arena_6", 
    "favorite_arena_8", 
    "favorite_arenas", 
    "favorite_primetime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanFavouriteAttrs._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanFavouriteAttrs._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ClanFavouriteAttrs object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanFavouriteAttrs._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ClanFavouriteAttrs object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanFavouriteAttrs.clan_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanFavouriteAttrs.favorite_arena_10

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanFavouriteAttrs.favorite_arena_6

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanFavouriteAttrs.favorite_arena_8

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanFavouriteAttrs.favorite_arenas

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanFavouriteAttrs.favorite_primetime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ClanGlobalMapStatsData(battles_lost, influence_points, provinces_captured, battles_played, battles_won, battles_played_on_6_level, battles_won_on_6_level, battles_played_on_8_level, battles_won_on_8_level, battles_played_on_10_level, battles_won_on_10_level, provinces_count)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "battles_lost", 
    "battles_played", 
    "battles_played_on_10_level", 
    "battles_played_on_6_level", 
    "battles_played_on_8_level", 
    "battles_won", 
    "battles_won_on_10_level", 
    "battles_won_on_6_level", 
    "battles_won_on_8_level", 
    "influence_points", 
    "provinces_captured", 
    "provinces_count"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ClanGlobalMapStatsData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ClanGlobalMapStatsData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData.battles_lost

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData.battles_played

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData.battles_played_on_10_level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData.battles_played_on_6_level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData.battles_played_on_8_level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData.battles_won

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData.battles_won_on_10_level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData.battles_won_on_6_level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData.battles_won_on_8_level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData.influence_points

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData.provinces_captured

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanGlobalMapStatsData.provinces_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanInviteData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ClanInviteData(account_id, clan_id, comment, created_at, id, sender_id, status, updated_at, status_changer_id)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "account_id", 
    "clan_id", 
    "comment", 
    "created_at", 
    "id", 
    "sender_id", 
    "status", 
    "status_changer_id", 
    "updated_at"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanInviteData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanInviteData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ClanInviteData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanInviteData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ClanInviteData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanInviteData.account_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanInviteData.clan_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanInviteData.comment

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanInviteData.created_at

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanInviteData.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanInviteData.sender_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanInviteData.status

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanInviteData.status_changer_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanInviteData.updated_at

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.items._ClanMemberData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ClanMemberData(account_id, role_bw_flag, clan_id, joined_at, ratings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "account_id", 
    "clan_id", 
    "joined_at", 
    "ratings", 
    "role_bw_flag"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanMemberData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanMemberData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanMemberData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ClanMemberData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanMemberData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanMemberData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ClanMemberData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanMemberData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanMemberData.account_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanMemberData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanMemberData.clan_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanMemberData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanMemberData.joined_at

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanMemberData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanMemberData.ratings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanMemberData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanMemberData.role_bw_flag

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanMemberData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ClanRatingsData(clan_id, efficiency, battles_count_avg, wins_ratio_avg, xp_avg, gm_elo_rating_6, gm_elo_rating_8, gm_elo_rating_10, gm_elo_rating_6_rank, gm_elo_rating_8_rank, gm_elo_rating_10_rank, fb_elo_rating_8, fb_elo_rating_10, fb_battles_count_10_28d, fs_battles_count_10_28d, gm_battles_count_28d, fs_battles_count_28d, fb_battles_count_28d)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "battles_count_avg", 
    "clan_id", 
    "efficiency", 
    "fb_battles_count_10_28d", 
    "fb_battles_count_28d", 
    "fb_elo_rating_10", 
    "fb_elo_rating_8", 
    "fs_battles_count_10_28d", 
    "fs_battles_count_28d", 
    "gm_battles_count_28d", 
    "gm_elo_rating_10", 
    "gm_elo_rating_10_rank", 
    "gm_elo_rating_6", 
    "gm_elo_rating_6_rank", 
    "gm_elo_rating_8", 
    "gm_elo_rating_8_rank", 
    "wins_ratio_avg", 
    "xp_avg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ClanRatingsData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ClanRatingsData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.battles_count_avg

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.clan_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.efficiency

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.fb_battles_count_10_28d

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 13

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.fb_battles_count_28d

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 17

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.fb_elo_rating_10

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 12

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.fb_elo_rating_8

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.fs_battles_count_10_28d

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 14

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.fs_battles_count_28d

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 16

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.gm_battles_count_28d

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 15

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.gm_elo_rating_10

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.gm_elo_rating_10_rank

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.gm_elo_rating_6

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.gm_elo_rating_6_rank

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.gm_elo_rating_8

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.gm_elo_rating_8_rank

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.wins_ratio_avg

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanRatingsData.xp_avg

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanSearchData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ClanSearchData(name, tag, motto, clan_id, leader_id, members_count, created_at, accepts_join_requests, treasury, clan_ratings_data)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accepts_join_requests", 
    "clan_id", 
    "clan_ratings_data", 
    "created_at", 
    "leader_id", 
    "members_count", 
    "motto", 
    "name", 
    "tag", 
    "treasury"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.items._ClanSearchData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanSearchData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ClanSearchData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanSearchData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ClanSearchData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanSearchData.accepts_join_requests

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.items._ClanSearchData.clan_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanSearchData.clan_ratings_data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanSearchData.created_at

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanSearchData.leader_id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanSearchData.members_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanSearchData.motto

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanSearchData.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanSearchData.tag

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanSearchData.treasury

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ClanStrongholdData(buildings, defence_attack_count, defence_success_attack_count, defence_battles_count, defence_capture_enemy_building_total_count, defence_combat_wins, defence_defence_count, defence_success_defence_count, defence_enemy_base_capture_count, defence_loss_own_building_total_count, defence_resource_capture_count, defence_resource_loss_count, sortie_absolute_battles_count, sortie_battles_count, sortie_champion_battles_count, sortie_fort_resource_in_middle, sortie_fort_resource_in_champion, sortie_fort_resource_in_absolute, sortie_middle_battles_count, sortie_wins, sortie_losses, level, total_resource_amount, defence_defence_efficiency, defence_attack_efficiency, fb_battles_count_8, fb_battles_count_10, defence_mode_is_activated, defence_hour)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "buildings", 
    "defence_attack_count", 
    "defence_attack_efficiency", 
    "defence_battles_count", 
    "defence_capture_enemy_building_total_count", 
    "defence_combat_wins", 
    "defence_defence_count", 
    "defence_defence_efficiency", 
    "defence_enemy_base_capture_count", 
    "defence_hour", 
    "defence_loss_own_building_total_count", 
    "defence_mode_is_activated", 
    "defence_resource_capture_count", 
    "defence_resource_loss_count", 
    "defence_success_attack_count", 
    "defence_success_defence_count", 
    "fb_battles_count_10", 
    "fb_battles_count_8", 
    "level", 
    "sortie_absolute_battles_count", 
    "sortie_battles_count", 
    "sortie_champion_battles_count", 
    "sortie_fort_resource_in_absolute", 
    "sortie_fort_resource_in_champion", 
    "sortie_fort_resource_in_middle", 
    "sortie_losses", 
    "sortie_middle_battles_count", 
    "sortie_wins", 
    "total_resource_amount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ClanStrongholdData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ClanStrongholdData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.buildings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_attack_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_attack_efficiency

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 24

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_battles_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_capture_enemy_building_total_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_combat_wins

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_defence_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_defence_efficiency

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 23

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_enemy_base_capture_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_hour

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 28

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_loss_own_building_total_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_mode_is_activated

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 27

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_resource_capture_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.clans.items._ClanStrongholdInfoData.defence_resource_loss_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.clans.items._ClanStrongholdInfoData.defence_success_attack_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.defence_success_defence_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.fb_battles_count_10

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 26

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.fb_battles_count_8

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 25

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 21

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.sortie_absolute_battles_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 12

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.sortie_battles_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 13

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.sortie_champion_battles_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 14

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.sortie_fort_resource_in_absolute

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 17

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.clans.items._ClanStrongholdInfoData.sortie_fort_resource_in_champion

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 16

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.clans.items._ClanStrongholdInfoData.sortie_fort_resource_in_middle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 15

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.clans.items._ClanStrongholdInfoData.sortie_losses

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 20

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.sortie_middle_battles_count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 18

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.sortie_wins

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 19

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._ClanStrongholdInfoData.total_resource_amount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 22

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.clans.items._GlobalMapFrontInfoData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_GlobalMapFrontInfoData(front_name, min_vehicle_level, max_vehicle_level)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "front_name", 
    "max_vehicle_level", 
    "min_vehicle_level"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.items._GlobalMapFrontInfoData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._GlobalMapFrontInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._GlobalMapFrontInfoData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _GlobalMapFrontInfoData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._GlobalMapFrontInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._GlobalMapFrontInfoData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _GlobalMapFrontInfoData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._GlobalMapFrontInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._GlobalMapFrontInfoData.front_name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._GlobalMapFrontInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._GlobalMapFrontInfoData.max_vehicle_level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._GlobalMapFrontInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.items._GlobalMapFrontInfoData.min_vehicle_level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._GlobalMapFrontInfoData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.items._HofAttrs

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_HofAttrs(status, errors)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "errors", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._HofAttrs._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._HofAttrs"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._HofAttrs._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _HofAttrs object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._HofAttrs"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._HofAttrs._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _HofAttrs object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._HofAttrs"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._HofAttrs.errors

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._HofAttrs"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._HofAttrs.status

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._HofAttrs"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items._StrongholdStatisticsData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ClanStrongholdData(elo_10, elo_8, elo_6, sorties_in_28_days, fort_battles_in_28_days, stronghold_level, leagues)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "elo_10", 
    "elo_6", 
    "elo_8", 
    "fort_battles_in_28_days", 
    "leagues", 
    "sorties_in_28_days", 
    "stronghold_level"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._StrongholdStatisticsData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items._StrongholdStatisticsData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ClanStrongholdData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items._StrongholdStatisticsData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ClanStrongholdData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items._StrongholdStatisticsData.elo_10

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items._StrongholdStatisticsData.elo_6

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items._StrongholdStatisticsData.elo_8

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items._StrongholdStatisticsData.fort_battles_in_28_days

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.clans.items._StrongholdStatisticsData.leagues

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items._StrongholdStatisticsData.sorties_in_28_days

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items._StrongholdStatisticsData.stronghold_level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.clans.items.fmtDelegat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.fmtZeroDivisionValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defValue=0, dummy=--)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.getTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (datetimeValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.items.simpleFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatter=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.clans.items._ClanGlobalMapStatsData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanGlobalMapStatsData.battles_played_on_8_level (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items._ClanGlobalMapStatsData._make (Runtime class dictionary)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanGlobalMapStatsData.battles_lost (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanGlobalMapStatsData.battles_won_on_10_level (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items._ClanGlobalMapStatsData._replace (Runtime class dictionary)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanGlobalMapStatsData.battles_won_on_6_level (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items._ClanGlobalMapStatsData._asdict (Runtime class dictionary)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanGlobalMapStatsData.provinces_captured (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanGlobalMapStatsData.battles_won (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanGlobalMapStatsData.battles_won_on_8_level (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanGlobalMapStatsData.battles_played (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanGlobalMapStatsData.battles_played_on_6_level (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanGlobalMapStatsData.provinces_count (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanGlobalMapStatsData.battles_played_on_10_level (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanGlobalMapStatsData.influence_points (Runtime property descriptor)
- gui.clans.items._ClanADInviteData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanADInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanADInviteData.account_id (Runtime property descriptor)
- gui.clans.items._ClanADInviteData - **DECLARES_METHOD** -> gui.clans.items._ClanADInviteData._make (Runtime class dictionary)
- gui.clans.items._ClanADInviteData - **DECLARES_METHOD** -> gui.clans.items._ClanADInviteData._replace (Runtime class dictionary)
- gui.clans.items._ClanADInviteData - **DECLARES_METHOD** -> gui.clans.items._ClanADInviteData._asdict (Runtime class dictionary)
- gui.clans.items._ClanADInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanADInviteData.id (Runtime property descriptor)
- gui.clans.items._ClanADInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanADInviteData.clan_id (Runtime property descriptor)
- gui.clans.items._ClanADInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanADInviteData.transaction_id (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._StrongholdStatisticsData - **DECLARES_PROPERTY** -> gui.clans.items._StrongholdStatisticsData.leagues (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData - **DECLARES_METHOD** -> gui.clans.items._StrongholdStatisticsData._make (Runtime class dictionary)
- gui.clans.items._StrongholdStatisticsData - **DECLARES_METHOD** -> gui.clans.items._StrongholdStatisticsData._replace (Runtime class dictionary)
- gui.clans.items._StrongholdStatisticsData - **DECLARES_METHOD** -> gui.clans.items._StrongholdStatisticsData._asdict (Runtime class dictionary)
- gui.clans.items._StrongholdStatisticsData - **DECLARES_PROPERTY** -> gui.clans.items._StrongholdStatisticsData.stronghold_level (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData - **DECLARES_PROPERTY** -> gui.clans.items._StrongholdStatisticsData.sorties_in_28_days (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData - **DECLARES_PROPERTY** -> gui.clans.items._StrongholdStatisticsData.elo_6 (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData - **DECLARES_PROPERTY** -> gui.clans.items._StrongholdStatisticsData.elo_10 (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData - **DECLARES_PROPERTY** -> gui.clans.items._StrongholdStatisticsData.elo_8 (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData - **DECLARES_PROPERTY** -> gui.clans.items._StrongholdStatisticsData.fort_battles_in_28_days (Runtime property descriptor)
- gui.clans.items.Building - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items.Building - **DECLARES_METHOD** -> gui.clans.items.Building._make (Runtime class dictionary)
- gui.clans.items.Building - **DECLARES_PROPERTY** -> gui.clans.items.Building.direction (Runtime property descriptor)
- gui.clans.items.Building - **DECLARES_METHOD** -> gui.clans.items.Building._replace (Runtime class dictionary)
- gui.clans.items.Building - **DECLARES_METHOD** -> gui.clans.items.Building._asdict (Runtime class dictionary)
- gui.clans.items.Building - **DECLARES_PROPERTY** -> gui.clans.items.Building.level (Runtime property descriptor)
- gui.clans.items.Building - **DECLARES_PROPERTY** -> gui.clans.items.Building.position (Runtime property descriptor)
- gui.clans.items.Building - **DECLARES_PROPERTY** -> gui.clans.items.Building.type (Runtime property descriptor)
- gui.clans.items._GlobalMapFrontInfoData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._GlobalMapFrontInfoData - **DECLARES_PROPERTY** -> gui.clans.items._GlobalMapFrontInfoData.front_name (Runtime property descriptor)
- gui.clans.items._GlobalMapFrontInfoData - **DECLARES_PROPERTY** -> gui.clans.items._GlobalMapFrontInfoData.min_vehicle_level (Runtime property descriptor)
- gui.clans.items._GlobalMapFrontInfoData - **DECLARES_METHOD** -> gui.clans.items._GlobalMapFrontInfoData._make (Runtime class dictionary)
- gui.clans.items._GlobalMapFrontInfoData - **DECLARES_METHOD** -> gui.clans.items._GlobalMapFrontInfoData._replace (Runtime class dictionary)
- gui.clans.items._GlobalMapFrontInfoData - **DECLARES_METHOD** -> gui.clans.items._GlobalMapFrontInfoData._asdict (Runtime class dictionary)
- gui.clans.items._GlobalMapFrontInfoData - **DECLARES_PROPERTY** -> gui.clans.items._GlobalMapFrontInfoData.max_vehicle_level (Runtime property descriptor)
- gui.clans.items - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.clans.items.CLAN_INVITE_STATES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.items.CLAN_INVITE_STATES - **DECLARES_METHOD** -> gui.clans.items.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- gui.clans.items - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.clans.items.ClanInviteWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.setChangerName (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.setUserName (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getStatusCode (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getAccountName (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getCreatedAt (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getBattleXpAvg (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getChangerDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getUpdatedAt (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.updatedAt (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.setStatusCode (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.message (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getChangerName (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.setInvite (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getStatus (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.createdAt (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.awgExp (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.setSenderName (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.sent (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.status (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.invite (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getSenderDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.personalRating (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.setSender (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.account (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.battlesCount (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getComment (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getChangedBy (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.userName (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getPersonalRating (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.sender (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanInviteWrapper.wins (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getAccountDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanInviteWrapper.getSenderName (Runtime class dictionary)
- gui.clans.items._ClanMemberData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanMemberData - **DECLARES_PROPERTY** -> gui.clans.items._ClanMemberData.account_id (Runtime property descriptor)
- gui.clans.items._ClanMemberData - **DECLARES_METHOD** -> gui.clans.items._ClanMemberData._make (Runtime class dictionary)
- gui.clans.items._ClanMemberData - **DECLARES_PROPERTY** -> gui.clans.items._ClanMemberData.joined_at (Runtime property descriptor)
- gui.clans.items._ClanMemberData - **DECLARES_METHOD** -> gui.clans.items._ClanMemberData._replace (Runtime class dictionary)
- gui.clans.items._ClanMemberData - **DECLARES_METHOD** -> gui.clans.items._ClanMemberData._asdict (Runtime class dictionary)
- gui.clans.items._ClanMemberData - **DECLARES_PROPERTY** -> gui.clans.items._ClanMemberData.ratings (Runtime property descriptor)
- gui.clans.items._ClanMemberData - **DECLARES_PROPERTY** -> gui.clans.items._ClanMemberData.role_bw_flag (Runtime property descriptor)
- gui.clans.items._ClanMemberData - **DECLARES_PROPERTY** -> gui.clans.items._ClanMemberData.clan_id (Runtime property descriptor)
- gui.clans.items.ClanStrongholdInfoData - **INHERITS** -> gui.clans.items.ClanStrongholdData (Runtime class __bases__)
- gui.clans.items.ClanStrongholdInfoData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getLevel (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getAttacksCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getSuccessAttacksCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getDefenceLostOwnBuildingsCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getSuccessDefencesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getSortieLossesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getDefenceHour (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getFbBattlesCount10 (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.isDefenceModeActivated (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getSortieAbsoluteBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getBuildings (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getSortieChampionResourcesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getDefenceLostResourcesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getSortieMiddleBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getDefenceCapturedEnemyBuildingsCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getFbBattlesCount8 (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getSortieBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getSortieWinsCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getDefencesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.hasFort (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getSortieChampionBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getDefenceCombatsCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getDefenceBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getSortieMiddleResourcesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getDefenceEnemyBaseCapturesPointsCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getDefenceCapturedResourcesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanStrongholdInfoData.getSortieAbsoluteResourcesCount (Runtime class dictionary)
- gui.clans.items._ClanSearchData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanSearchData - **DECLARES_PROPERTY** -> gui.clans.items._ClanSearchData.clan_ratings_data (Runtime property descriptor)
- gui.clans.items._ClanSearchData - **DECLARES_PROPERTY** -> gui.clans.items._ClanSearchData.leader_id (Runtime property descriptor)
- gui.clans.items._ClanSearchData - **DECLARES_METHOD** -> gui.clans.items._ClanSearchData._make (Runtime class dictionary)
- gui.clans.items._ClanSearchData - **DECLARES_METHOD** -> gui.clans.items._ClanSearchData._replace (Runtime class dictionary)
- gui.clans.items._ClanSearchData - **DECLARES_PROPERTY** -> gui.clans.items._ClanSearchData.tag (Runtime property descriptor)
- gui.clans.items._ClanSearchData - **DECLARES_METHOD** -> gui.clans.items._ClanSearchData._asdict (Runtime class dictionary)
- gui.clans.items._ClanSearchData - **DECLARES_PROPERTY** -> gui.clans.items._ClanSearchData.motto (Runtime property descriptor)
- gui.clans.items._ClanSearchData - **DECLARES_PROPERTY** -> gui.clans.items._ClanSearchData.members_count (Runtime property descriptor)
- gui.clans.items._ClanSearchData - **DECLARES_PROPERTY** -> gui.clans.items._ClanSearchData.name (Runtime property descriptor)
- gui.clans.items._ClanSearchData - **DECLARES_PROPERTY** -> gui.clans.items._ClanSearchData.created_at (Runtime property descriptor)
- gui.clans.items._ClanSearchData - **DECLARES_PROPERTY** -> gui.clans.items._ClanSearchData.accepts_join_requests (Runtime property descriptor)
- gui.clans.items._ClanSearchData - **DECLARES_PROPERTY** -> gui.clans.items._ClanSearchData.clan_id (Runtime property descriptor)
- gui.clans.items._ClanSearchData - **DECLARES_PROPERTY** -> gui.clans.items._ClanSearchData.treasury (Runtime property descriptor)
- gui.clans.items._ClanCreateInviteData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanCreateInviteData - **DECLARES_METHOD** -> gui.clans.items._ClanCreateInviteData._make (Runtime class dictionary)
- gui.clans.items._ClanCreateInviteData - **DECLARES_METHOD** -> gui.clans.items._ClanCreateInviteData._replace (Runtime class dictionary)
- gui.clans.items._ClanCreateInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanCreateInviteData.clan_id (Runtime property descriptor)
- gui.clans.items._ClanCreateInviteData - **DECLARES_METHOD** -> gui.clans.items._ClanCreateInviteData._asdict (Runtime class dictionary)
- gui.clans.items._ClanCreateInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanCreateInviteData.id (Runtime property descriptor)
- gui.clans.items._ClanCreateInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanCreateInviteData.account_id (Runtime property descriptor)
- gui.clans.items.ClanRatingsData - **INHERITS** -> gui.clans.items.ClanRatingsData (Runtime class __bases__)
- gui.clans.items.ClanRatingsData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getWinsRatioAvg (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getGlobalMapBattlesFor28Days (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getBattlesCountAvg (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.isGlobalMapOutdated (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData._getCriticalFields (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.isBattlesOutdated (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getGlobalMapEloRating8 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getEloRating10 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getGlobalMapEloRatingRank8 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getEloRating8 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.isActive (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.isSortiesOutdated (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.hasFortRating (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getEfficiency (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getGlobalMapEloRatingRank10 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getGlobalMapEloRating6 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getGlobalMapEloRatingRank6 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.ClanRatingsData.getGlobalMapEloRating10 (Runtime class dictionary)
- gui.clans.items - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.items.ClanStrongholdData (Instance found in module global namespace)
- gui.clans.items.ClanInviteData - **INHERITS** -> gui.clans.items._ClanInviteData (Runtime class __bases__)
- gui.clans.items.ClanInviteData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.getStatus (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.fromClanApplicationItem (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.getDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.getSenderDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.getChangerDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.getCreatedAt (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.fromClanInviteItem (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.fromClanCreateInviteData (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.isActive (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.getUpdatedAt (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.getComment (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.getChangedBy (Runtime class dictionary)
- gui.clans.items.ClanInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanInviteData.getAccountDbID (Runtime class dictionary)
- gui.clans.items._ClanFavouriteAttrs - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanFavouriteAttrs - **DECLARES_PROPERTY** -> gui.clans.items._ClanFavouriteAttrs.favorite_arena_10 (Runtime property descriptor)
- gui.clans.items._ClanFavouriteAttrs - **DECLARES_METHOD** -> gui.clans.items._ClanFavouriteAttrs._make (Runtime class dictionary)
- gui.clans.items._ClanFavouriteAttrs - **DECLARES_PROPERTY** -> gui.clans.items._ClanFavouriteAttrs.favorite_primetime (Runtime property descriptor)
- gui.clans.items._ClanFavouriteAttrs - **DECLARES_METHOD** -> gui.clans.items._ClanFavouriteAttrs._replace (Runtime class dictionary)
- gui.clans.items._ClanFavouriteAttrs - **DECLARES_METHOD** -> gui.clans.items._ClanFavouriteAttrs._asdict (Runtime class dictionary)
- gui.clans.items._ClanFavouriteAttrs - **DECLARES_PROPERTY** -> gui.clans.items._ClanFavouriteAttrs.clan_id (Runtime property descriptor)
- gui.clans.items._ClanFavouriteAttrs - **DECLARES_PROPERTY** -> gui.clans.items._ClanFavouriteAttrs.favorite_arena_6 (Runtime property descriptor)
- gui.clans.items._ClanFavouriteAttrs - **DECLARES_PROPERTY** -> gui.clans.items._ClanFavouriteAttrs.favorite_arenas (Runtime property descriptor)
- gui.clans.items._ClanFavouriteAttrs - **DECLARES_PROPERTY** -> gui.clans.items._ClanFavouriteAttrs.favorite_arena_8 (Runtime property descriptor)
- gui.clans.items._AccountClanRatingsData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._AccountClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._AccountClanRatingsData.account_id (Runtime property descriptor)
- gui.clans.items._AccountClanRatingsData - **DECLARES_METHOD** -> gui.clans.items._AccountClanRatingsData._make (Runtime class dictionary)
- gui.clans.items._AccountClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._AccountClanRatingsData.xp_amount (Runtime property descriptor)
- gui.clans.items._AccountClanRatingsData - **DECLARES_METHOD** -> gui.clans.items._AccountClanRatingsData._replace (Runtime class dictionary)
- gui.clans.items._AccountClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._AccountClanRatingsData.global_rating (Runtime property descriptor)
- gui.clans.items._AccountClanRatingsData - **DECLARES_METHOD** -> gui.clans.items._AccountClanRatingsData._asdict (Runtime class dictionary)
- gui.clans.items._AccountClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._AccountClanRatingsData.battles_count (Runtime property descriptor)
- gui.clans.items._AccountClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._AccountClanRatingsData.battle_avg_xp (Runtime property descriptor)
- gui.clans.items._AccountClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._AccountClanRatingsData.battle_avg_performance (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.sortie_fort_resource_in_champion (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items._ClanStrongholdInfoData._make (Runtime class dictionary)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_mode_is_activated (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.fb_battles_count_8 (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items._ClanStrongholdInfoData._asdict (Runtime class dictionary)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.fb_battles_count_10 (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_defence_efficiency (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_battles_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.sortie_fort_resource_in_middle (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.sortie_absolute_battles_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.total_resource_amount (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_loss_own_building_total_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.sortie_fort_resource_in_absolute (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_combat_wins (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.buildings (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_success_defence_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_attack_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_defence_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_METHOD** -> gui.clans.items._ClanStrongholdInfoData._replace (Runtime class dictionary)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_capture_enemy_building_total_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.sortie_middle_battles_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_success_attack_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.sortie_battles_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_attack_efficiency (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.sortie_champion_battles_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.level (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_enemy_base_capture_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_resource_capture_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.sortie_wins (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.sortie_losses (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_resource_loss_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanStrongholdInfoData.defence_hour (Runtime property descriptor)
- gui.clans.items.AccountClanRatingsData - **INHERITS** -> gui.clans.items._AccountClanRatingsData (Runtime class __bases__)
- gui.clans.items.AccountClanRatingsData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.AccountClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.AccountClanRatingsData.getGlobalRating (Runtime class dictionary)
- gui.clans.items.AccountClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.AccountClanRatingsData.getBattleXpAvg (Runtime class dictionary)
- gui.clans.items.AccountClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.AccountClanRatingsData.getXp (Runtime class dictionary)
- gui.clans.items.AccountClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.AccountClanRatingsData.getBattlesCount (Runtime class dictionary)
- gui.clans.items.AccountClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.AccountClanRatingsData.getAccountDbID (Runtime class dictionary)
- gui.clans.items.AccountClanRatingsData - **DECLARES_METHOD** -> gui.clans.items.AccountClanRatingsData.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.items.ClanADInviteData - **INHERITS** -> gui.clans.items._ClanADInviteData (Runtime class __bases__)
- gui.clans.items.ClanADInviteData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanADInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanADInviteData.getTransactionID (Runtime class dictionary)
- gui.clans.items.ClanADInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanADInviteData.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanADInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanADInviteData.getDbID (Runtime class dictionary)
- gui.clans.items.ClanADInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanADInviteData.getAccountDbID (Runtime class dictionary)
- gui.clans.items._ClanInviteData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanInviteData.comment (Runtime property descriptor)
- gui.clans.items._ClanInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanInviteData.status (Runtime property descriptor)
- gui.clans.items._ClanInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanInviteData.account_id (Runtime property descriptor)
- gui.clans.items._ClanInviteData - **DECLARES_METHOD** -> gui.clans.items._ClanInviteData._make (Runtime class dictionary)
- gui.clans.items._ClanInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanInviteData.sender_id (Runtime property descriptor)
- gui.clans.items._ClanInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanInviteData.updated_at (Runtime property descriptor)
- gui.clans.items._ClanInviteData - **DECLARES_METHOD** -> gui.clans.items._ClanInviteData._replace (Runtime class dictionary)
- gui.clans.items._ClanInviteData - **DECLARES_METHOD** -> gui.clans.items._ClanInviteData._asdict (Runtime class dictionary)
- gui.clans.items._ClanInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanInviteData.status_changer_id (Runtime property descriptor)
- gui.clans.items._ClanInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanInviteData.id (Runtime property descriptor)
- gui.clans.items._ClanInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanInviteData.created_at (Runtime property descriptor)
- gui.clans.items._ClanInviteData - **DECLARES_PROPERTY** -> gui.clans.items._ClanInviteData.clan_id (Runtime property descriptor)
- gui.clans.items.StrongholdStatisticsData - **INHERITS** -> gui.clans.items.ClanStrongholdData (Runtime class __bases__)
- gui.clans.items.StrongholdStatisticsData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.clans.items.StrongholdStatisticsData.getLeagues (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.clans.items.StrongholdStatisticsData.getElo8 (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.clans.items.StrongholdStatisticsData.getElo6 (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.clans.items.StrongholdStatisticsData.getStrongholdLevel (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.clans.items.StrongholdStatisticsData.getElo10 (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.clans.items.StrongholdStatisticsData.hasFortBattles (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.clans.items.StrongholdStatisticsData.getSortiesIn28Days (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.clans.items.StrongholdStatisticsData.getFortBattlesIn28Days (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.clans.items.StrongholdStatisticsData.hasSorties (Runtime class dictionary)
- gui.clans.items - **IMPORTS** -> gui.clans.formatters (Runtime module namespace reference)
- gui.clans.items.ClanFavouriteAttrs - **INHERITS** -> gui.clans.items._ClanFavouriteAttrs (Runtime class __bases__)
- gui.clans.items.ClanFavouriteAttrs - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanFavouriteAttrs - **DECLARES_METHOD** -> gui.clans.items.ClanFavouriteAttrs.getFavouriteArena6 (Runtime class dictionary)
- gui.clans.items.ClanFavouriteAttrs - **DECLARES_METHOD** -> gui.clans.items.ClanFavouriteAttrs.getFavouriteArena10 (Runtime class dictionary)
- gui.clans.items.ClanFavouriteAttrs - **DECLARES_METHOD** -> gui.clans.items.ClanFavouriteAttrs.getFavouriteArena8 (Runtime class dictionary)
- gui.clans.items.ClanFavouriteAttrs - **DECLARES_METHOD** -> gui.clans.items.ClanFavouriteAttrs.getFavoritePrimetime (Runtime class dictionary)
- gui.clans.items._ClanRatingsData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.fs_battles_count_10_28d (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.fb_elo_rating_10 (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items._ClanRatingsData._make (Runtime class dictionary)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.fb_elo_rating_8 (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.gm_elo_rating_8_rank (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.gm_elo_rating_6_rank (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.efficiency (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.fs_battles_count_28d (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.gm_elo_rating_8 (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items._ClanRatingsData._asdict (Runtime class dictionary)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.gm_elo_rating_10_rank (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.gm_elo_rating_6 (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.gm_elo_rating_10 (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.fb_battles_count_10_28d (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_METHOD** -> gui.clans.items._ClanRatingsData._replace (Runtime class dictionary)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.fb_battles_count_28d (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.battles_count_avg (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.xp_avg (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.clan_id (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.wins_ratio_avg (Runtime property descriptor)
- gui.clans.items._ClanRatingsData - **DECLARES_PROPERTY** -> gui.clans.items._ClanRatingsData.gm_battles_count_28d (Runtime property descriptor)
- gui.clans.items.ClanProvinceData - **INHERITS** -> gui.clans.items._ClanProvinceData (Runtime class __bases__)
- gui.clans.items.ClanProvinceData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getPillageCooldown (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getPrimeTime (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getFrontLevel (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getTurnsOwned (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getPillageEndDatetime (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getArenaId (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getUserPrimeTime (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getArenaName (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getRevenue (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getPeripheryID (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getFrontLocalizedName (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.isHqConnected (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getPeripheryName (Runtime class dictionary)
- gui.clans.items.ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items.ClanProvinceData.getProvinceLocalizedName (Runtime class dictionary)
- gui.clans.items.FieldsCheckerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.items.FieldsCheckerMixin - **DECLARES_METHOD** -> gui.clans.items.FieldsCheckerMixin.isFieldValid (Runtime class dictionary)
- gui.clans.items.FieldsCheckerMixin - **DECLARES_METHOD** -> gui.clans.items.FieldsCheckerMixin.isValid (Runtime class dictionary)
- gui.clans.items.FieldsCheckerMixin - **DECLARES_METHOD** -> gui.clans.items.FieldsCheckerMixin._getCriticalFields (Runtime class dictionary)
- gui.clans.items.FieldsCheckerMixin - **DECLARES_METHOD** -> gui.clans.items.FieldsCheckerMixin.update (Runtime class dictionary)
- gui.clans.items._HofAttrs - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._HofAttrs - **DECLARES_PROPERTY** -> gui.clans.items._HofAttrs.status (Runtime property descriptor)
- gui.clans.items._HofAttrs - **DECLARES_METHOD** -> gui.clans.items._HofAttrs._make (Runtime class dictionary)
- gui.clans.items._HofAttrs - **DECLARES_METHOD** -> gui.clans.items._HofAttrs._replace (Runtime class dictionary)
- gui.clans.items._HofAttrs - **DECLARES_PROPERTY** -> gui.clans.items._HofAttrs.errors (Runtime property descriptor)
- gui.clans.items._HofAttrs - **DECLARES_METHOD** -> gui.clans.items._HofAttrs._asdict (Runtime class dictionary)
- gui.clans.items._ClanExtInfoData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanExtInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanExtInfoData.leader_id (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items._ClanExtInfoData._make (Runtime class dictionary)
- gui.clans.items._ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items._ClanExtInfoData._replace (Runtime class dictionary)
- gui.clans.items._ClanExtInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanExtInfoData.tag (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items._ClanExtInfoData._asdict (Runtime class dictionary)
- gui.clans.items._ClanExtInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanExtInfoData.motto (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanExtInfoData.members_count (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanExtInfoData.name (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanExtInfoData.created_at (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanExtInfoData.accepts_join_requests (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanExtInfoData.clan_id (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData - **DECLARES_PROPERTY** -> gui.clans.items._ClanExtInfoData.treasury (Runtime property descriptor)
- gui.clans.items.ClanSearchData - **INHERITS** -> gui.clans.items._ClanSearchData (Runtime class __bases__)
- gui.clans.items.ClanSearchData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.getClanMotto (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.getBattleXpAvg (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.isValid (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData._getCriticalFields (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.getCreationDate (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.getPersonalRating (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.getClanAbbrev (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.getBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.getClanName (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.getMembersCount (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.getClanFullName (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.canAcceptsJoinRequests (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.getLeaderDbID (Runtime class dictionary)
- gui.clans.items.ClanSearchData - **DECLARES_METHOD** -> gui.clans.items.ClanSearchData.isClanActive (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **INHERITS** -> gui.clans.items.ClanExtInfoData (Runtime class __bases__)
- gui.clans.items.ClanExtInfoData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData.getClanName (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData.getFreePlaces (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData.getMembersCount (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData.getCreatedAt (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData.getMotto (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData.isOpened (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData._getCriticalFields (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData.getFullName (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData.getDbID (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData.hasFreePlaces (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData.getTag (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData.getTreasuryValue (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData - **DECLARES_METHOD** -> gui.clans.items.ClanExtInfoData.getLeaderDbID (Runtime class dictionary)
- gui.clans.items.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.isoformat (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.ctime (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.replace (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.utctimetuple (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.utcoffset (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.utcnow (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.date (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.now (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.dst (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.astimezone (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.strptime (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.fromtimestamp (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.utcfromtimestamp (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.combine (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.timetuple (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.time (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.timetz (Runtime class dictionary)
- gui.clans.items.datetime - **DECLARES_METHOD** -> gui.clans.items.datetime.tzname (Runtime class dictionary)
- gui.clans.items - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.clans.items.ClanCommonData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.getAvgExp (Runtime class dictionary)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.getAbbrev (Runtime class dictionary)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.fromClanSearchData (Runtime class dictionary)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.getMotto (Runtime class dictionary)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.getWinsRatio (Runtime class dictionary)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.getBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.fromClanPersonalInviteWrapper (Runtime class dictionary)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.isActive (Runtime class dictionary)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.getFullName (Runtime class dictionary)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.getDbID (Runtime class dictionary)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.getRating (Runtime class dictionary)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.getName (Runtime class dictionary)
- gui.clans.items.ClanCommonData - **DECLARES_METHOD** -> gui.clans.items.ClanCommonData.getLeaderDbID (Runtime class dictionary)
- gui.clans.items._ClanProvinceData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.front_name (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.revenue (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items._ClanProvinceData._make (Runtime class dictionary)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.prime_time (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.front_name_localized (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items._ClanProvinceData._replace (Runtime class dictionary)
- gui.clans.items._ClanProvinceData - **DECLARES_METHOD** -> gui.clans.items._ClanProvinceData._asdict (Runtime class dictionary)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.turns_owned (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.province_id (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.hq_connected (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.pillage_cooldown (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.pillage_end_datetime (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.arena_id (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.frontInfo (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.province_id_localized (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.game_map (Runtime property descriptor)
- gui.clans.items._ClanProvinceData - **DECLARES_PROPERTY** -> gui.clans.items._ClanProvinceData.periphery (Runtime property descriptor)
- gui.clans.items.ClanGlobalMapStatsData - **INHERITS** -> gui.clans.items.ClanGlobalMapStatsData (Runtime class __bases__)
- gui.clans.items.ClanGlobalMapStatsData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getWins10LevelEfficiency (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getLoosesCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getWinsEfficiency (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getWinsCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getBattles10LevelCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getWins6LevelCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getWins8LevelCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getBattles6LevelCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getCurrentProvincesCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getCapturedProvincesCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getWins8LevelEfficiency (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getBattles8LevelCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getInfluencePointsCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getWins6LevelEfficiency (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.getWins10LevelCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData - **DECLARES_METHOD** -> gui.clans.items.ClanGlobalMapStatsData.hasGlobalMap (Runtime class dictionary)
- gui.clans.items.AccountClanData - **INHERITS** -> gui.clans.items._AccountClanData (Runtime class __bases__)
- gui.clans.items.AccountClanData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.AccountClanData - **DECLARES_METHOD** -> gui.clans.items.AccountClanData.getClanCooldownTill (Runtime class dictionary)
- gui.clans.items.AccountClanData - **DECLARES_METHOD** -> gui.clans.items.AccountClanData.getDbID (Runtime class dictionary)
- gui.clans.items.BuildingStats - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items.BuildingStats - **DECLARES_METHOD** -> gui.clans.items.BuildingStats._make (Runtime class dictionary)
- gui.clans.items.BuildingStats - **DECLARES_PROPERTY** -> gui.clans.items.BuildingStats.hp (Runtime property descriptor)
- gui.clans.items.BuildingStats - **DECLARES_METHOD** -> gui.clans.items.BuildingStats._replace (Runtime class dictionary)
- gui.clans.items.BuildingStats - **DECLARES_METHOD** -> gui.clans.items.BuildingStats._asdict (Runtime class dictionary)
- gui.clans.items.BuildingStats - **DECLARES_PROPERTY** -> gui.clans.items.BuildingStats.level (Runtime property descriptor)
- gui.clans.items.BuildingStats - **DECLARES_PROPERTY** -> gui.clans.items.BuildingStats.storage (Runtime property descriptor)
- gui.clans.items.BuildingStats - **DECLARES_PROPERTY** -> gui.clans.items.BuildingStats.position (Runtime property descriptor)
- gui.clans.items.BuildingStats - **DECLARES_PROPERTY** -> gui.clans.items.BuildingStats.type (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.clanRatings (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.clanName (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getCreatedAt (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getBattleXpAvg (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getChangerDbID (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getClanMotto (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getUpdatedAt (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.updatedAt (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.message (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getLeaderDbID (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.setInvite (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getStatus (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.createdAt (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.awgExp (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.setSenderName (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.isClanActive (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getClanFullName (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.status (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.invite (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.clanInfo (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.personalRating (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getClanName (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getClanAbbrev (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.battlesCount (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getComment (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getChangedBy (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getPersonalRating (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.wins (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_PROPERTY** -> gui.clans.items.ClanPersonalInviteWrapper.sent (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getDbID (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper - **DECLARES_METHOD** -> gui.clans.items.ClanPersonalInviteWrapper.getSenderName (Runtime class dictionary)
- gui.clans.items._AccountClanData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._AccountClanData - **DECLARES_PROPERTY** -> gui.clans.items._AccountClanData.account_id (Runtime property descriptor)
- gui.clans.items._AccountClanData - **DECLARES_METHOD** -> gui.clans.items._AccountClanData._make (Runtime class dictionary)
- gui.clans.items._AccountClanData - **DECLARES_PROPERTY** -> gui.clans.items._AccountClanData.joined_at (Runtime property descriptor)
- gui.clans.items._AccountClanData - **DECLARES_METHOD** -> gui.clans.items._AccountClanData._replace (Runtime class dictionary)
- gui.clans.items._AccountClanData - **DECLARES_PROPERTY** -> gui.clans.items._AccountClanData.role_name (Runtime property descriptor)
- gui.clans.items._AccountClanData - **DECLARES_METHOD** -> gui.clans.items._AccountClanData._asdict (Runtime class dictionary)
- gui.clans.items._AccountClanData - **DECLARES_PROPERTY** -> gui.clans.items._AccountClanData.role_bw_flag (Runtime property descriptor)
- gui.clans.items._AccountClanData - **DECLARES_PROPERTY** -> gui.clans.items._AccountClanData.clan_id (Runtime property descriptor)
- gui.clans.items._AccountClanData - **DECLARES_PROPERTY** -> gui.clans.items._AccountClanData.in_clan_cooldown_till (Runtime property descriptor)
- gui.clans.items.ClanMemberData - **INHERITS** -> gui.clans.items._ClanMemberData (Runtime class __bases__)
- gui.clans.items.ClanMemberData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanMemberData - **DECLARES_METHOD** -> gui.clans.items.ClanMemberData.getGlobalRating (Runtime class dictionary)
- gui.clans.items.ClanMemberData - **DECLARES_METHOD** -> gui.clans.items.ClanMemberData.getBattleXpAvg (Runtime class dictionary)
- gui.clans.items.ClanMemberData - **DECLARES_METHOD** -> gui.clans.items.ClanMemberData.getXp (Runtime class dictionary)
- gui.clans.items.ClanMemberData - **DECLARES_METHOD** -> gui.clans.items.ClanMemberData.getRoleString (Runtime class dictionary)
- gui.clans.items.ClanMemberData - **DECLARES_METHOD** -> gui.clans.items.ClanMemberData.getDaysInClan (Runtime class dictionary)
- gui.clans.items.ClanMemberData - **DECLARES_METHOD** -> gui.clans.items.ClanMemberData.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanMemberData - **DECLARES_METHOD** -> gui.clans.items.ClanMemberData.getJoiningTime (Runtime class dictionary)
- gui.clans.items.ClanMemberData - **DECLARES_METHOD** -> gui.clans.items.ClanMemberData.getDbID (Runtime class dictionary)
- gui.clans.items.ClanMemberData - **DECLARES_METHOD** -> gui.clans.items.ClanMemberData.getRole (Runtime class dictionary)
- gui.clans.items.ClanMemberData - **DECLARES_METHOD** -> gui.clans.items.ClanMemberData.getRoleIcon (Runtime class dictionary)
- gui.clans.items.ClanMemberData - **DECLARES_METHOD** -> gui.clans.items.ClanMemberData.getBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanMemberData - **DECLARES_METHOD** -> gui.clans.items.ClanMemberData.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.items.ClanCreateInviteData - **INHERITS** -> gui.clans.items._ClanCreateInviteData (Runtime class __bases__)
- gui.clans.items.ClanCreateInviteData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanCreateInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanCreateInviteData.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanCreateInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanCreateInviteData.getDbID (Runtime class dictionary)
- gui.clans.items.ClanCreateInviteData - **DECLARES_METHOD** -> gui.clans.items.ClanCreateInviteData.getAccountDbID (Runtime class dictionary)
- gui.clans.items.GlobalMapFrontInfoData - **INHERITS** -> gui.clans.items._GlobalMapFrontInfoData (Runtime class __bases__)
- gui.clans.items.GlobalMapFrontInfoData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.GlobalMapFrontInfoData - **DECLARES_METHOD** -> gui.clans.items.GlobalMapFrontInfoData.getMinVehicleLevel (Runtime class dictionary)
- gui.clans.items.GlobalMapFrontInfoData - **DECLARES_METHOD** -> gui.clans.items.GlobalMapFrontInfoData.getFrontName (Runtime class dictionary)
- gui.clans.items.GlobalMapFrontInfoData - **DECLARES_METHOD** -> gui.clans.items.GlobalMapFrontInfoData.getMaxVehicleLevel (Runtime class dictionary)
- gui.clans.items.HofAttrs - **INHERITS** -> gui.clans.items._HofAttrs (Runtime class __bases__)
- gui.clans.items.HofAttrs - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.HofAttrs - **DECLARES_METHOD** -> gui.clans.items.HofAttrs.getErrors (Runtime class dictionary)
- gui.clans.items.HofAttrs - **DECLARES_METHOD** -> gui.clans.items.HofAttrs.getStatus (Runtime class dictionary)