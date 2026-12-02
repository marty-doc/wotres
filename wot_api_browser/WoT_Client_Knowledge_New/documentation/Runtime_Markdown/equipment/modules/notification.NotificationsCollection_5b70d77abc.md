# notification.NotificationsCollection

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/notification.NotificationsCollection
- **Objects:** 42
- **Updated:** 2026-12-02 11:22:06

## Objects

### notification.NotificationsCollection

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/NotificationsCollection.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Event", 
    "ITEMS_MAX_LENGTHS", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "NOTIFICATION_TYPE", 
    "NotificationsCollection", 
    "SearchCriteria", 
    "_NotificationDecorator", 
    "absolute_import"
  ]
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### notification.NotificationsCollection.NOTIFICATION_TYPE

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

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.NotificationsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_NotificationsCollection__removeNotification", 
    "addItem", 
    "clear", 
    "default", 
    "getItem", 
    "getListIterator", 
    "removeItem", 
    "removeItemsByType", 
    "updateItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.NotificationsCollection._NotificationsCollection__removeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.NotificationsCollection.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.NotificationsCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.NotificationsCollection.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.NotificationsCollection.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.NotificationsCollection.getListIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.NotificationsCollection.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.NotificationsCollection.removeItemsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.NotificationsCollection.updateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, itemID, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.SearchCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_typeID", 
    "clear", 
    "getType"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.SearchCriteria.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection.SearchCriteria"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection.SearchCriteria.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection.SearchCriteria"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_entity", 
    "_entityID", 
    "_isOrderChanged", 
    "_make", 
    "_settings", 
    "_vo", 
    "clear", 
    "decrementCounterOnHidden", 
    "getButtonLayout", 
    "getCounterInfo", 
    "getEntity", 
    "getGroup", 
    "getID", 
    "getListVO", 
    "getOrder", 
    "getPopUpVO", 
    "getPriorityLevel", 
    "getSavedData", 
    "getSettings", 
    "getType", 
    "isAlert", 
    "isNotify", 
    "isOrderChanged", 
    "isPinned", 
    "isShouldCountOnlyOnce", 
    "onlyNCList", 
    "onlyPopUp", 
    "showAt", 
    "update"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.decrementCounterOnHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Statistics and Analytics, Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.getButtonLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.getCounterInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Statistics and Analytics, Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.getEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.getListVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.getPopUpVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.getPriorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### notification.NotificationsCollection._NotificationDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.isAlert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.isOrderChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.isPinned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.isShouldCountOnlyOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.onlyNCList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.onlyPopUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.showAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### notification.NotificationsCollection._NotificationDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

## Relationships

- notification.NotificationsCollection._NotificationDecorator - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.onlyNCList (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.getPopUpVO (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator._make (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.getType (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.isOrderChanged (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.getID (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.update (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.getSettings (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.isNotify (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.getEntity (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.getButtonLayout (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.onlyPopUp (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.getGroup (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.isPinned (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.getSavedData (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.clear (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.getPriorityLevel (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.getListVO (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.getOrder (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.getCounterInfo (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.showAt (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator - **DECLARES_METHOD** -> notification.NotificationsCollection._NotificationDecorator.isAlert (Runtime class dictionary)
- notification.NotificationsCollection.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationsCollection.NotificationsCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationsCollection.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsCollection.NotificationsCollection.updateItem (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsCollection.NotificationsCollection.getListIterator (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsCollection.NotificationsCollection._NotificationsCollection__removeNotification (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsCollection.NotificationsCollection.default (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsCollection.NotificationsCollection.clear (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsCollection.NotificationsCollection.addItem (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsCollection.NotificationsCollection.getItem (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsCollection.NotificationsCollection.removeItem (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsCollection.NotificationsCollection.removeItemsByType (Runtime class dictionary)
- notification.NotificationsCollection.SearchCriteria - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.NotificationsCollection.SearchCriteria - **DECLARES_METHOD** -> notification.NotificationsCollection.SearchCriteria.clear (Runtime class dictionary)
- notification.NotificationsCollection.SearchCriteria - **DECLARES_METHOD** -> notification.NotificationsCollection.SearchCriteria.getType (Runtime class dictionary)
- notification.NotificationsCollection - **IMPORTS** -> Event (Runtime module namespace reference)