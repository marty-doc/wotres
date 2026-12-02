# one_time_gift.notification.decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.notification.decorators
- **Objects:** 19
- **Updated:** 2026-12-02 11:22:16

## Objects

### one_time_gift.notification.decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/notification/decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MessageDecorator", 
    "NOTIFICATION_TYPE", 
    "NotificationGroup", 
    "NotificationGuiSettings", 
    "RewardAvailableDecorator", 
    "absolute_import", 
    "g_settings"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.MessageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.MessageDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.MessageDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.MessageDecorator.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.MessageDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.MessageDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.MessageDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.NOTIFICATION_TYPE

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

**Additional Topics:** Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.NotificationGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.NotificationGuiSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_NotificationGuiSettings__customEvent", 
    "_NotificationGuiSettings__validate", 
    "auxData", 
    "decorator", 
    "getCustomEvent", 
    "groupID", 
    "isAlert", 
    "isNotify", 
    "lifeTime", 
    "messageSubtype", 
    "messageType", 
    "onlyNCList", 
    "onlyPopUp", 
    "priorityLevel", 
    "setCustomEvent", 
    "showAt"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### one_time_gift.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Security and Validation, Social Features and Communication

### one_time_gift.notification.decorators.NotificationGuiSettings.getCustomEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### one_time_gift.notification.decorators.NotificationGuiSettings.setCustomEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### one_time_gift.notification.decorators.RewardAvailableDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LIFETIME_IN_MS", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.RewardAvailableDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.RewardAvailableDecorator"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.RewardAvailableDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.RewardAvailableDecorator"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.RewardAvailableDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.RewardAvailableDecorator"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### one_time_gift.notification.decorators.RewardAvailableDecorator.isPinned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.decorators.RewardAvailableDecorator"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

## Relationships

- one_time_gift.notification.decorators.RewardAvailableDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- one_time_gift.notification.decorators.RewardAvailableDecorator - **DECLARES_METHOD** -> one_time_gift.notification.decorators.RewardAvailableDecorator.isPinned (Runtime class dictionary)
- one_time_gift.notification.decorators.RewardAvailableDecorator - **DECLARES_METHOD** -> one_time_gift.notification.decorators.RewardAvailableDecorator.getSavedData (Runtime class dictionary)
- one_time_gift.notification.decorators.RewardAvailableDecorator - **DECLARES_METHOD** -> one_time_gift.notification.decorators.RewardAvailableDecorator.getType (Runtime class dictionary)
- one_time_gift.notification.decorators.RewardAvailableDecorator - **DECLARES_METHOD** -> one_time_gift.notification.decorators.RewardAvailableDecorator.getGroup (Runtime class dictionary)
- one_time_gift.notification.decorators.NotificationGuiSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> one_time_gift.notification.decorators.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- one_time_gift.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> one_time_gift.notification.decorators.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- one_time_gift.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> one_time_gift.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- one_time_gift.notification.decorators.NotificationGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.notification.decorators.MessageDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- one_time_gift.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> one_time_gift.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- one_time_gift.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> one_time_gift.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- one_time_gift.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> one_time_gift.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- one_time_gift.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> one_time_gift.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- one_time_gift.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> one_time_gift.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- one_time_gift.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> one_time_gift.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- one_time_gift.notification.decorators.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)