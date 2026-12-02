# gui.wgcg.clan.contexts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.wgcg.clan.contexts
- **Objects:** 192
- **Updated:** 2026-12-02 11:17:50

## Objects

### gui.wgcg.clan.contexts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/clan/contexts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "ACCEPT_INVITES_COOLDOWN", 
    "AcceptApplicationCtx", 
    "AcceptInviteCtx", 
    "AccountApplicationsCountCtx", 
    "AccountApplicationsCtx", 
    "AccountClanRatingsCtx", 
    "AccountInvitesCtx", 
    "AccountsInfoBaseCtx", 
    "AccountsInfoCtx", 
    "ClanApplicationsCtx", 
    "ClanFavouriteAttributesCtx", 
    "ClanGlobalMapStatsCtx", 
    "ClanInfoCtx", 
    "ClanInvitesCtx", 
    "ClanMembersCtx", 
    "ClanRatingsCtx", 
    "ClanRequestBaseCtx", 
    "ClansInfoCtx", 
    "CommonWebRequestCtx", 
    "CreateInviteCtx", 
    "DECLINE_INVITES_COOLDOWN", 
    "DeclineApplicationCtx", 
    "DeclineInviteCtx", 
    "DeclineInvitesCtx", 
    "GetAccountAppsCount", 
    "GetAccountInvitesCount", 
    "GetClanAppsCount", 
    "GetClanInfoCtx", 
    "GetClanInvitesCount", 
    "GetFrontsCtx", 
    "GetProvincesCtx", 
    "GetRecommendedClansCtx", 
    "PaginatorCtx", 
    "ReprInjector", 
    "SEND_INVITES_COOLDOWN", 
    "SearchClansCtx", 
    "StrongholdEventClanInfoCtx", 
    "StrongholdEventSettingsCtx", 
    "TotalInfoCtx", 
    "WebRequestDataType", 
    "_BaseSearchClanContext", 
    "items", 
    "makeTupleByDict", 
    "stronghold_event"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ACCEPT_INVITES_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.AcceptApplicationCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getApplicationDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AcceptApplicationCtx.getApplicationDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AcceptApplicationCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AcceptApplicationCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AcceptApplicationCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AcceptApplicationCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AcceptApplicationCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AcceptApplicationCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AcceptApplicationCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AcceptApplicationCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AcceptApplicationCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AcceptApplicationCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AcceptApplicationCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.AcceptInviteCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.AcceptInviteCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AcceptInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.AcceptInviteCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AcceptInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.AcceptInviteCtx.getInviteDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AcceptInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.AcceptInviteCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AcceptInviteCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AcceptInviteCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AcceptInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.AccountApplicationsCountCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.TotalInfoCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountApplicationsCountCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCountCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountApplicationsCountCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCountCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.AccountApplicationsCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountApplicationsCtx.getAccountDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountApplicationsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountApplicationsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountApplicationsCtx.getStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountApplicationsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.AccountClanRatingsCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountClanRatingsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountClanRatingsCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountClanRatingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountClanRatingsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountInvitesCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.AccountInvitesCtx.getAccountDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.AccountInvitesCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.AccountInvitesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountInvitesCtx.getStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.AccountInvitesCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.AccountsInfoBaseCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountsInfoBaseCtx.getAccountsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountsInfoBaseCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountsInfoCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountsInfoCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountsInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountsInfoCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountsInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.AccountsInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.AccountsInfoCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanApplicationsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getClanDbID", 
    "getDataObj", 
    "getRequestType", 
    "getStatuses", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanApplicationsCtx.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanApplicationsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanApplicationsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanApplicationsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanApplicationsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanApplicationsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanApplicationsCtx.getStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanApplicationsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanApplicationsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanApplicationsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getClanID", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, XML and Game Configuration

### gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getClanID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, XML and Game Configuration

### gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, XML and Game Configuration

### gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, XML and Game Configuration

### gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.ClanInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanInfoCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanInfoCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanInfoCtx.getFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanInfoCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanInfoCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.ClanInfoCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanInvitesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getClanDbID", 
    "getDataObj", 
    "getRequestType", 
    "getStatuses", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.ClanInvitesCtx.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.ClanInvitesCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.ClanInvitesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanInvitesCtx.getStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.ClanInvitesCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.ClanMembersCtx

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
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanMembersCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanMembersCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanMembersCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanMembersCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanMembersCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanMembersCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanRatingsCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanRatingsCtx.getClanIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanRatingsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanRatingsCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanRatingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanRatingsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanRequestBaseCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getClanID", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanRequestBaseCtx.getClanID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanRequestBaseCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanRequestBaseCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClanRequestBaseCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClansInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getClanIDs", 
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClansInfoCtx.getClanIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClansInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClansInfoCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClansInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClansInfoCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClansInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClansInfoCtx.getFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClansInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClansInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClansInfoCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ClansInfoCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ClansInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.CommonWebRequestCtx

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

### gui.wgcg.clan.contexts.CommonWebRequestCtx._getOwnClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.CommonWebRequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.CommonWebRequestCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.CommonWebRequestCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.CommonWebRequestCtx.getFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.CommonWebRequestCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.CommonWebRequestCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.CommonWebRequestCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.CreateInviteCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getAccountDbIDs", 
    "getClanDbID", 
    "getComment", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.CreateInviteCtx.getAccountDbIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.CreateInviteCtx.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.CreateInviteCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.CreateInviteCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.CreateInviteCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.CreateInviteCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.CreateInviteCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.CreateInviteCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.DECLINE_INVITES_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.DeclineApplicationCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getApplicationDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.DeclineApplicationCtx.getApplicationDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineApplicationCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.DeclineApplicationCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineApplicationCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.DeclineApplicationCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineApplicationCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.DeclineApplicationCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineApplicationCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.DeclineApplicationCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineApplicationCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.DeclineApplicationCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineApplicationCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.DeclineInviteCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.DeclineInviteCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.DeclineInviteCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.DeclineInviteCtx.getInviteDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.DeclineInviteCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInviteCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.DeclineInviteCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInviteCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.DeclineInvitesCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.DeclineInvitesCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.DeclineInvitesCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.DeclineInvitesCtx.getInviteDbIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.DeclineInvitesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.DeclineInvitesCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.GetAccountAppsCount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.AccountApplicationsCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetAccountAppsCount.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetAccountAppsCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetAccountAppsCount.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetAccountAppsCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.GetAccountAppsCount.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetAccountAppsCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetAccountInvitesCount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.AccountInvitesCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.GetAccountInvitesCount.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetAccountInvitesCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.GetAccountInvitesCount.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetAccountInvitesCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.GetAccountInvitesCount.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetAccountInvitesCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.GetClanAppsCount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanApplicationsCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetClanAppsCount.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetClanAppsCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetClanAppsCount.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetClanAppsCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.GetClanAppsCount.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetClanAppsCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetClanInfoCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetClanInfoCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetClanInfoCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetClanInfoCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetClanInvitesCount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanInvitesCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.GetClanInvitesCount.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetClanInvitesCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.GetClanInvitesCount.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetClanInvitesCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.GetClanInvitesCount.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetClanInvitesCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.GetFrontsCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetFrontsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetFrontsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetFrontsCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetFrontsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetFrontsCtx.getProvincesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetFrontsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetFrontsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetFrontsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetProvincesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetProvincesCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetProvincesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetProvincesCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetProvincesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetProvincesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetProvincesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetProvincesCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetProvincesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

### gui.wgcg.clan.contexts.GetRecommendedClansCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.GetRecommendedClansCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.GetRecommendedClansCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.PaginatorCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.PaginatorCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.PaginatorCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.PaginatorCtx.getFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.PaginatorCtx.getLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.PaginatorCtx.getOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.PaginatorCtx.getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.PaginatorCtx.isGetTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ReprInjector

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.SEND_INVITES_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### gui.wgcg.clan.contexts.SearchClansCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getRequestType", 
    "getSearchCriteria"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts._BaseSearchClanContext"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.SearchClansCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.SearchClansCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.SearchClansCtx.getSearchCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.SearchClansCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.wgcg.clan.contexts.StrongholdEventSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.wgcg.clan.contexts.StrongholdEventSettingsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.StrongholdEventSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.wgcg.clan.contexts.StrongholdEventSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.StrongholdEventSettingsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.clan.contexts.StrongholdEventSettingsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.StrongholdEventSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.wgcg.clan.contexts.TotalInfoCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.TotalInfoCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.TotalInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.TotalInfoCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.TotalInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.TotalInfoCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts.TotalInfoCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.WebRequestDataType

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

### gui.wgcg.clan.contexts._BaseSearchClanContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts._BaseSearchClanContext.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts._BaseSearchClanContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts._BaseSearchClanContext.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.clan.contexts._BaseSearchClanContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.wgcg.clan.contexts.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

## Relationships

- gui.wgcg.clan.contexts.PaginatorCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.PaginatorCtx.getOffset (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.PaginatorCtx.getLimit (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.PaginatorCtx.getTotalCount (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.PaginatorCtx.isGetTotalCount (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.PaginatorCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.PaginatorCtx.getFields (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.PaginatorCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountsInfoBaseCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountsInfoBaseCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountsInfoBaseCtx.getAccountsIDs (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInvitesCtx - **INHERITS** -> gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanInvitesCtx.getStatuses (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanInvitesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanInvitesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanInvitesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanInvitesCtx.getClanDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.TotalInfoCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.TotalInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.TotalInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.TotalInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.TotalInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.TotalInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.TotalInfoCtx.getID (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInvitesCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.DeclineInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineInvitesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineInvitesCtx.getInviteDbIDs (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineInvitesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineInvitesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineInvitesCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanAppsCount - **INHERITS** -> gui.wgcg.clan.contexts.ClanApplicationsCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetClanAppsCount - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetClanAppsCount.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanAppsCount - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetClanAppsCount.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanAppsCount - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetClanAppsCount.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.clan.contexts.ReprInjector - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ReprInjector.simple (Runtime class dictionary)
- gui.wgcg.clan.contexts.ReprInjector - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ReprInjector.withParent (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.CreateInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CreateInviteCtx.getAccountDbIDs (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CreateInviteCtx.getClanDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CreateInviteCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CreateInviteCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CreateInviteCtx.getComment (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CreateInviteCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CreateInviteCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CreateInviteCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCountCtx - **INHERITS** -> gui.wgcg.base.contexts.TotalInfoCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountApplicationsCountCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountApplicationsCountCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCountCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountApplicationsCountCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptInviteCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AcceptInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AcceptInviteCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AcceptInviteCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AcceptInviteCtx.getInviteDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AcceptInviteCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AcceptInviteCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.StrongholdEventSettingsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.StrongholdEventSettingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.StrongholdEventSettingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.StrongholdEventSettingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.StrongholdEventSettingsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.StrongholdEventSettingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.StrongholdEventSettingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptApplicationCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AcceptApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AcceptApplicationCtx.getApplicationDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AcceptApplicationCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AcceptApplicationCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AcceptApplicationCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AcceptApplicationCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AcceptApplicationCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx - **INHERITS** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRequestBaseCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanRequestBaseCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRequestBaseCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRequestBaseCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRequestBaseCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx.getClanID (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getClanID (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetFrontsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetFrontsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetFrontsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetFrontsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetFrontsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetFrontsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetFrontsCtx.getProvincesIDs (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetFrontsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetFrontsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetAccountInvitesCount - **INHERITS** -> gui.wgcg.clan.contexts.AccountInvitesCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetAccountInvitesCount - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetAccountInvitesCount.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetAccountInvitesCount - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetAccountInvitesCount.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetAccountInvitesCount - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetAccountInvitesCount.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClansInfoCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClansInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClansInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClansInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClansInfoCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClansInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClansInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClansInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClansInfoCtx.getFields (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClansInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClansInfoCtx.getClanIDs (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClansInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClansInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanInfoCtx - **INHERITS** -> gui.wgcg.clan.contexts.AccountsInfoCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetClanInfoCtx.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetClanInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetClanInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts._BaseSearchClanContext - **INHERITS** -> gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts._BaseSearchClanContext - **DECLARES_METHOD** -> gui.wgcg.clan.contexts._BaseSearchClanContext.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts._BaseSearchClanContext - **DECLARES_METHOD** -> gui.wgcg.clan.contexts._BaseSearchClanContext.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInfoCtx - **INHERITS** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanInfoCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanInfoCtx.getFields (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanInfoCtx.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountClanRatingsCtx - **INHERITS** -> gui.wgcg.base.contexts.AccountsInfoBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountClanRatingsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetAccountAppsCount - **INHERITS** -> gui.wgcg.clan.contexts.AccountApplicationsCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetAccountAppsCount - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetAccountAppsCount.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetAccountAppsCount - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetAccountAppsCount.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetAccountAppsCount - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetAccountAppsCount.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts - **IMPORTS** -> gui.clans.items (Runtime module namespace reference)
- gui.wgcg.clan.contexts.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountInvitesCtx - **INHERITS** -> gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountInvitesCtx.getStatuses (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountInvitesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountInvitesCtx.getAccountDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountInvitesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountInvitesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountInvitesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineApplicationCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.DeclineApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineApplicationCtx.getApplicationDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineApplicationCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineApplicationCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineApplicationCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineApplicationCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineApplicationCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineApplicationCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanMembersCtx - **INHERITS** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanMembersCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanMembersCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanMembersCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanMembersCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanMembersCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanMembersCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetRecommendedClansCtx - **INHERITS** -> gui.wgcg.clan.contexts._BaseSearchClanContext (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetRecommendedClansCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetRecommendedClansCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanInvitesCount - **INHERITS** -> gui.wgcg.clan.contexts.ClanInvitesCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetClanInvitesCount - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetClanInvitesCount.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanInvitesCount - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetClanInvitesCount.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanInvitesCount - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetClanInvitesCount.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCtx - **INHERITS** -> gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountApplicationsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountApplicationsCtx.getStatuses (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountApplicationsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountApplicationsCtx.getAccountDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountApplicationsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountApplicationsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetProvincesCtx - **INHERITS** -> gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetProvincesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetProvincesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetProvincesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetProvincesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetProvincesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetProvincesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetProvincesCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.GetProvincesCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanApplicationsCtx - **INHERITS** -> gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanApplicationsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanApplicationsCtx.getStatuses (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanApplicationsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanApplicationsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanApplicationsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanApplicationsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanApplicationsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanApplicationsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanApplicationsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanApplicationsCtx.getClanDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountsInfoCtx - **INHERITS** -> gui.wgcg.base.contexts.AccountsInfoBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountsInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountsInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountsInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountsInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountsInfoCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.AccountsInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInviteCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.DeclineInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineInviteCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineInviteCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineInviteCtx.getInviteDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineInviteCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInviteCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.DeclineInviteCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts - **IMPORTS** -> gui.clans.data_wrapper.stronghold_event (Runtime module namespace reference)
- gui.wgcg.clan.contexts.SearchClansCtx - **INHERITS** -> gui.wgcg.clan.contexts._BaseSearchClanContext (Runtime class __bases__)
- gui.wgcg.clan.contexts.SearchClansCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.SearchClansCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.SearchClansCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.SearchClansCtx.getSearchCriteria (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRatingsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanRatingsCtx.getClanIDs (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRatingsCtx - **DECLARES_METHOD** -> gui.wgcg.clan.contexts.ClanRatingsCtx.getDefDataObj (Runtime class dictionary)