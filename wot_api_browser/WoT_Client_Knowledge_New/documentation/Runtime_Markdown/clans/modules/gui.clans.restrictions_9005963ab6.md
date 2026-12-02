# gui.clans.restrictions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.restrictions
- **Objects:** 64
- **Updated:** 2026-12-02 11:04:51

## Objects

### gui.clans.restrictions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/restrictions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountClanLimits", 
    "BaseAccountClanLimits", 
    "CLAN_MEMBER_FLAGS", 
    "ClanMemberPermissions", 
    "DefaultAccountClanLimits", 
    "DefaultClanMemberPermissions", 
    "IItemsCache", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "MAY_SEE_TREASURY", 
    "_CCR", 
    "dependency", 
    "error", 
    "isClanEnabled", 
    "isOutOfWallet", 
    "isValidPattern", 
    "success", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.AccountClanLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_AccountClanLimits__checkPermissions", 
    "canAcceptApplication", 
    "canAcceptInvite", 
    "canDeclineApplication", 
    "canDeclineInvite", 
    "canHandleClanInvites", 
    "canRevokeApplication", 
    "canRevokeInvite", 
    "canSearchClans", 
    "canSeeTreasury", 
    "canSendApplication", 
    "canSendInvite"
  ], 
  "bases": [
    "gui.clans.restrictions.BaseAccountClanLimits"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.AccountClanLimits._AccountClanLimits__checkPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.AccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.AccountClanLimits.canAcceptApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.AccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.AccountClanLimits.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.AccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.restrictions.AccountClanLimits.canDeclineApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.AccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.AccountClanLimits.canDeclineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.AccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.restrictions.AccountClanLimits.canHandleClanInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.AccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.restrictions.AccountClanLimits.canRevokeApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.AccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.AccountClanLimits.canRevokeInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.AccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.restrictions.AccountClanLimits.canSearchClans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pattern)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.AccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.AccountClanLimits.canSeeTreasury

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.AccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.AccountClanLimits.canSendApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.AccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.AccountClanLimits.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.AccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.restrictions.BaseAccountClanLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "canAcceptApplication", 
    "canAcceptInvite", 
    "canDeclineApplication", 
    "canDeclineInvite", 
    "canHandleClanInvites", 
    "canRevokeApplication", 
    "canRevokeInvite", 
    "canSearchClans", 
    "canSeeTreasury", 
    "canSendApplication", 
    "canSendInvite"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.BaseAccountClanLimits.canAcceptApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.BaseAccountClanLimits.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.restrictions.BaseAccountClanLimits.canDeclineApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.BaseAccountClanLimits.canDeclineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.restrictions.BaseAccountClanLimits.canHandleClanInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.restrictions.BaseAccountClanLimits.canRevokeApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.BaseAccountClanLimits.canRevokeInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.restrictions.BaseAccountClanLimits.canSearchClans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pattern)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.BaseAccountClanLimits.canSeeTreasury

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.BaseAccountClanLimits.canSendApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.BaseAccountClanLimits.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.clans.restrictions.CLAN_MEMBER_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "COMMANDER", 
    "DIPLOMAT", 
    "JUNIOR", 
    "LEADER", 
    "MAY_ACTIVATE_ORDER", 
    "MAY_CHANGE_COMMANDER", 
    "MAY_CHANGE_ROLE", 
    "MAY_CHANGE_SETTINGS", 
    "MAY_EDIT_RECRUIT_PROFILE", 
    "MAY_EXCHANGE_MONEY", 
    "MAY_HANDLE_INVITES", 
    "MAY_INVITE", 
    "MAY_REMOVE_CLAN", 
    "MAY_REMOVE_MEMBERS", 
    "PRIVATE", 
    "RECRUIT", 
    "RECRUITER", 
    "RESERVIST", 
    "STAFF", 
    "TREASURER", 
    "VICE_LEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.ClanMemberPermissions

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

### gui.clans.restrictions.ClanMemberPermissions._ClanMemberPermissions__checkFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canActivateReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canChangeCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.restrictions.ClanMemberPermissions.canChangeRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canChangeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.clans.restrictions.ClanMemberPermissions.canDeclineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canEditRecruiterProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canExchangeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canHandleClanInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canRemoveClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canRemoveMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canRevokeApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canSeeClans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canSendApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.canTrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.ClanMemberPermissions.isValidAccountType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.clans.restrictions.DefaultAccountClanLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.clans.restrictions.BaseAccountClanLimits"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.DefaultClanMemberPermissions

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

### gui.clans.restrictions.IItemsCache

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

### gui.clans.restrictions.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.restrictions.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.restrictions.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.restrictions.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.restrictions.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.restrictions.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.restrictions.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.clans.restrictions.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.clans.restrictions.MAY_SEE_TREASURY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions._CCR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ALREADY_IN_CLAN", 
    "CANT_HANDLE_INVITES", 
    "CANT_SEE_TREASURY", 
    "CANT_SEND_INVITES", 
    "CLAN_APPLICATION_ALREADY_SENT", 
    "CLAN_CONSCRIPTION_CLOSED", 
    "CLAN_ENTER_COOLDOWN", 
    "CLAN_INVITE_ALREADY_RECEIVED", 
    "CLAN_IS_FULL", 
    "CLAN_SEND_INVITES_LIMIT_REACHED", 
    "DEFAULT", 
    "FORBIDDEN_ACCOUNT_TYPE", 
    "NO_RESTRICTIONS", 
    "OWN_CLAN", 
    "RESYNCHRONIZE", 
    "SEARCH_PATTERN_INVALID", 
    "SENT_INVITES_LIMIT_REACHED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.error

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reason)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.isClanEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.isOutOfWallet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.isValidPattern

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pattern)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.restrictions.success

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.clans.restrictions.DefaultClanMemberPermissions - **INHERITS** -> gui.clans.restrictions.ClanMemberPermissions (Runtime class __bases__)
- gui.clans.restrictions.DefaultAccountClanLimits - **INHERITS** -> gui.clans.restrictions.BaseAccountClanLimits (Runtime class __bases__)
- gui.clans.restrictions.ClanMemberPermissions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canRemoveClan (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions._ClanMemberPermissions__checkFlags (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canSendApplication (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canAcceptInvite (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canRemoveMembers (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canChangeCommander (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canChangeSettings (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canHandleClanInvites (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canTrade (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canExchangeMoney (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.isValidAccountType (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canRevokeApplication (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canDeclineInvite (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canActivateReserves (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canChangeRole (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canEditRecruiterProfile (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions - **DECLARES_METHOD** -> gui.clans.restrictions.ClanMemberPermissions.canSeeClans (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits - **INHERITS** -> gui.clans.restrictions.BaseAccountClanLimits (Runtime class __bases__)
- gui.clans.restrictions.AccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.AccountClanLimits.canSeeTreasury (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.AccountClanLimits.canHandleClanInvites (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.AccountClanLimits.canSendApplication (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.AccountClanLimits.canSearchClans (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.AccountClanLimits.canRevokeInvite (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.AccountClanLimits.canRevokeApplication (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.AccountClanLimits.canDeclineApplication (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.AccountClanLimits.canDeclineInvite (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.AccountClanLimits.canAcceptApplication (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.AccountClanLimits.canAcceptInvite (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.AccountClanLimits._AccountClanLimits__checkPermissions (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.AccountClanLimits.canSendInvite (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.restrictions.BaseAccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.BaseAccountClanLimits.canHandleClanInvites (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.BaseAccountClanLimits.canSendApplication (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.BaseAccountClanLimits.canSearchClans (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.BaseAccountClanLimits.canRevokeInvite (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.BaseAccountClanLimits.canRevokeApplication (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.BaseAccountClanLimits.canDeclineApplication (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.BaseAccountClanLimits.canDeclineInvite (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.BaseAccountClanLimits.canAcceptApplication (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.BaseAccountClanLimits.canAcceptInvite (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.BaseAccountClanLimits.canSeeTreasury (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits - **DECLARES_METHOD** -> gui.clans.restrictions.BaseAccountClanLimits.canSendInvite (Runtime class dictionary)
- gui.clans.restrictions - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.clans.restrictions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.clans.restrictions.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.clans.restrictions.IItemsCache - **DECLARES_PROPERTY** -> gui.clans.restrictions.IItemsCache.waitForSync (Runtime property descriptor)
- gui.clans.restrictions.IItemsCache - **DECLARES_PROPERTY** -> gui.clans.restrictions.IItemsCache.items (Runtime property descriptor)
- gui.clans.restrictions.IItemsCache - **DECLARES_PROPERTY** -> gui.clans.restrictions.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.clans.restrictions.IItemsCache - **DECLARES_METHOD** -> gui.clans.restrictions.IItemsCache.update (Runtime class dictionary)
- gui.clans.restrictions.IItemsCache - **DECLARES_METHOD** -> gui.clans.restrictions.IItemsCache.fini (Runtime class dictionary)
- gui.clans.restrictions.IItemsCache - **DECLARES_METHOD** -> gui.clans.restrictions.IItemsCache.init (Runtime class dictionary)
- gui.clans.restrictions.IItemsCache - **DECLARES_METHOD** -> gui.clans.restrictions.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.clans.restrictions._CCR - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.restrictions.CLAN_MEMBER_FLAGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)