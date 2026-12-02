# notification.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/notification.settings
- **Objects:** 19
- **Updated:** 2026-12-02 11:22:08

## Objects

### notification.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DEF_ICON_NAME", 
    "DEF_ICON_PATH", 
    "ITEMS_MAX_LENGTHS", 
    "LIST_SCROLL_STEP_FACTOR", 
    "NOTIFICATION_BUTTON_STATE", 
    "NOTIFICATION_STATE", 
    "NOTIFICATION_TYPE", 
    "NotificationData", 
    "R", 
    "ScalarTypes", 
    "absolute_import", 
    "backport", 
    "log", 
    "logging", 
    "makePathToIcon", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### notification.settings.DEF_ICON_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{0:>s}_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### notification.settings.DEF_ICON_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/library/{0:>s}-1.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Social Features and Communication, XML and Game Configuration

### notification.settings.LIST_SCROLL_STEP_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### notification.settings.NOTIFICATION_BUTTON_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "ENABLED", 
    "HIDDEN", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### notification.settings.NOTIFICATION_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LIST", 
    "POPUPS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### notification.settings.NOTIFICATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### notification.settings.NotificationData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

NotificationData(entityID, savedData, priorityLevel, entity)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entity", 
    "entityID", 
    "priorityLevel", 
    "savedData"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.settings.NotificationData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.settings.NotificationData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### notification.settings.NotificationData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new NotificationData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.settings.NotificationData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### notification.settings.NotificationData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new NotificationData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.settings.NotificationData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### notification.settings.NotificationData.entity

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.settings.NotificationData"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.settings.NotificationData.entityID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.settings.NotificationData"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Social Features and Communication

### notification.settings.NotificationData.priorityLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.settings.NotificationData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### notification.settings.NotificationData.savedData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.settings.NotificationData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### notification.settings.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### notification.settings.log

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication, XML and Game Configuration

### notification.settings.makePathToIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iconName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Social Features and Communication, XML and Game Configuration

### notification.settings.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

## Relationships

- notification.settings - **IMPORTS** -> logging (Runtime module namespace reference)
- notification.settings - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- notification.settings.NotificationData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- notification.settings.NotificationData - **DECLARES_PROPERTY** -> notification.settings.NotificationData.priorityLevel (Runtime property descriptor)
- notification.settings.NotificationData - **DECLARES_METHOD** -> notification.settings.NotificationData._make (Runtime class dictionary)
- notification.settings.NotificationData - **DECLARES_PROPERTY** -> notification.settings.NotificationData.entity (Runtime property descriptor)
- notification.settings.NotificationData - **DECLARES_METHOD** -> notification.settings.NotificationData._replace (Runtime class dictionary)
- notification.settings.NotificationData - **DECLARES_METHOD** -> notification.settings.NotificationData._asdict (Runtime class dictionary)
- notification.settings.NotificationData - **DECLARES_PROPERTY** -> notification.settings.NotificationData.savedData (Runtime property descriptor)
- notification.settings.NotificationData - **DECLARES_PROPERTY** -> notification.settings.NotificationData.entityID (Runtime property descriptor)
- notification.settings - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- notification.settings.NOTIFICATION_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.settings.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.settings.NOTIFICATION_BUTTON_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)