# notification.NotificationsModel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/notification.NotificationsModel
- **Objects:** 35
- **Updated:** 2026-12-02 11:22:06

## Objects

### notification.NotificationsModel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/NotificationsModel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Event", 
    "NOTIFICATION_STATE", 
    "NotificationsCollection", 
    "NotificationsListeners", 
    "NotificationsModel", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NOTIFICATION_STATE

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsCollection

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsCollection._NotificationsCollection__removeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsCollection.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsCollection.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsCollection.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsCollection.getListIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsCollection.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsCollection.removeItemsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsCollection.updateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, itemID, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsListeners

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### notification.NotificationsModel.NotificationsListeners.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsListeners"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### notification.NotificationsModel.NotificationsListeners.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsListeners"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### notification.NotificationsModel.NotificationsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_NotificationsModel__onNotificationRemoved", 
    "_NotificationsModel__setDisplayState", 
    "addNotification", 
    "cleanUp", 
    "collection", 
    "decrementNotifiedMessagesCount", 
    "getDisplayState", 
    "getFirstEntry", 
    "getNotification", 
    "getNotifiedMessagesCount", 
    "hasNotification", 
    "incrementNotifiedMessagesCount", 
    "removeNotification", 
    "removeNotificationsByType", 
    "resetNotifiedMessagesCount", 
    "setListDisplayState", 
    "setPopupsDisplayState", 
    "setup", 
    "updateNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel._NotificationsModel__onNotificationRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, groupID, countOnce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel._NotificationsModel__setDisplayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.addNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.cleanUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.decrementNotifiedMessagesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, typeID, entityID, countOnlyOnce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.getDisplayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.getFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.getNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.getNotifiedMessagesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.hasNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.incrementNotifiedMessagesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, typeID, entityID, countOnlyOnce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.removeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.removeNotificationsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.resetNotifiedMessagesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.setListDisplayState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.setPopupsDisplayState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsModel.NotificationsModel.updateNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, entity, isStateChanged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- notification.NotificationsModel.NotificationsListeners - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- notification.NotificationsModel.NotificationsListeners - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsListeners.start (Runtime class dictionary)
- notification.NotificationsModel.NotificationsListeners - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsListeners.stop (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationsModel.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsCollection.updateItem (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsCollection.getListIterator (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsCollection._NotificationsCollection__removeNotification (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsCollection.default (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsCollection.clear (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsCollection.addItem (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsCollection.getItem (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsCollection.removeItem (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsCollection.removeItemsByType (Runtime class dictionary)
- notification.NotificationsModel.NOTIFICATION_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationsModel.NotificationsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.getFirstEntry (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.hasNotification (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.updateNotification (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.incrementNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_PROPERTY** -> notification.NotificationsModel.NotificationsModel.collection (Runtime property descriptor)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.cleanUp (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.decrementNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.removeNotificationsByType (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.setPopupsDisplayState (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.setListDisplayState (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.getNotification (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.removeNotification (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel._NotificationsModel__setDisplayState (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.getNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.addNotification (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.resetNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.setup (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel._NotificationsModel__onNotificationRemoved (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationsModel.NotificationsModel.getDisplayState (Runtime class dictionary)
- notification.NotificationsModel - **IMPORTS** -> Event (Runtime module namespace reference)