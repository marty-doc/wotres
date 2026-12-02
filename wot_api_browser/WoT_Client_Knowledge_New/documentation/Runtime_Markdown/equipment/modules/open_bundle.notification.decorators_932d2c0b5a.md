# open_bundle.notification.decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.notification.decorators
- **Objects:** 45
- **Updated:** 2026-12-02 11:22:23

## Objects

### open_bundle.notification.decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/notification/decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "GFNotificationTemplates", 
    "IOpenBundleController", 
    "MessageDecorator", 
    "NOTIFICATION_BUTTON_STATE", 
    "NOTIFICATION_TYPE", 
    "NotificationGroup", 
    "NotificationGuiSettings", 
    "OpenBundleReminderDecorator", 
    "OpenBundleStartDecorator", 
    "absolute_import", 
    "dependency", 
    "g_settings"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.GFNotificationTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SPECIAL_REWARDS_NOTIFICATION", 
    "START_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### open_bundle.notification.decorators.IOpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.IOpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Python API and Object Model, Social Features and Communication

### open_bundle.notification.decorators.MessageDecorator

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

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.MessageDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.MessageDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.MessageDecorator.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.MessageDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.MessageDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.MessageDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.NOTIFICATION_BUTTON_STATE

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

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.NOTIFICATION_TYPE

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

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.NotificationGroup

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

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.NotificationGuiSettings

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

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Security and Validation, Social Features and Communication

### open_bundle.notification.decorators.NotificationGuiSettings.getCustomEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### open_bundle.notification.decorators.NotificationGuiSettings.setCustomEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### open_bundle.notification.decorators.OpenBundleReminderDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_OpenBundleReminderDecorator__ENTITY_ID", 
    "_OpenBundleReminderDecorator__makeEntity", 
    "_OpenBundleReminderDecorator__makeSettings", 
    "_OpenBundleReminderDecorator__openBundle", 
    "_OpenBundleReminderDecorator__update", 
    "_OpenBundleReminderDecorator__updateEntityButtons", 
    "_getEvents", 
    "_make", 
    "getSavedData"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, savedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Social Features and Communication

### open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Social Features and Communication

### open_bundle.notification.decorators.OpenBundleReminderDecorator._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.OpenBundleReminderDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.OpenBundleReminderDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.OpenBundleStartDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenBundleStartDecorator__makeEntity", 
    "_OpenBundleStartDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.OpenBundleStartDecorator._OpenBundleStartDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.OpenBundleStartDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Social Features and Communication

### open_bundle.notification.decorators.OpenBundleStartDecorator._OpenBundleStartDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.OpenBundleStartDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.OpenBundleStartDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.OpenBundleStartDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.decorators.OpenBundleStartDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.decorators.OpenBundleStartDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

## Relationships

- open_bundle.notification.decorators.OpenBundleStartDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- open_bundle.notification.decorators.OpenBundleStartDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.OpenBundleStartDecorator._OpenBundleStartDecorator__makeSettings (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleStartDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.OpenBundleStartDecorator._OpenBundleStartDecorator__makeEntity (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleStartDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.OpenBundleStartDecorator.getType (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleStartDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.OpenBundleStartDecorator.getGroup (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.notification.decorators.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.notification.decorators.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.notification.decorators.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.decorators.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- open_bundle.notification.decorators.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.OpenBundleReminderDecorator._make (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.OpenBundleReminderDecorator.getSavedData (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__updateEntityButtons (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeSettings (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.OpenBundleReminderDecorator._getEvents (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeEntity (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__update (Runtime class dictionary)
- open_bundle.notification.decorators.GFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.notification.decorators - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- open_bundle.notification.decorators.NotificationGuiSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> open_bundle.notification.decorators.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- open_bundle.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> open_bundle.notification.decorators.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- open_bundle.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> open_bundle.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- open_bundle.notification.decorators.NotificationGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.notification.decorators.MessageDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- open_bundle.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- open_bundle.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- open_bundle.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- open_bundle.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- open_bundle.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- open_bundle.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> open_bundle.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- open_bundle.notification.decorators.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.notification.decorators.NOTIFICATION_BUTTON_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)