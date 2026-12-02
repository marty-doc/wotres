# notification.NotificationMVC

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/notification.NotificationMVC
- **Objects:** 35
- **Updated:** 2026-12-02 11:22:06

## Objects

### notification.NotificationMVC

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/NotificationMVC.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AlertController", 
    "NotificationsActionsHandlers", 
    "NotificationsCounter", 
    "NotificationsModel", 
    "_NotificationMVC", 
    "absolute_import", 
    "g_instance"
  ]
}

**Additional Topics:** Social Features and Communication

### notification.NotificationMVC.AlertController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isAlertShowing", 
    "showAlertMessage"
  ], 
  "bases": [
    "notification.BaseMessagesController.BaseMessagesController"
  ]
}

**Additional Topics:** Entities and Components, Social Features and Communication

### notification.NotificationMVC.AlertController.isAlertShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.AlertController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### notification.NotificationMVC.AlertController.showAlertMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.AlertController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### notification.NotificationMVC.NotificationsActionsHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_NotificationsActionsHandlers__multi", 
    "_NotificationsActionsHandlers__single", 
    "cleanUp", 
    "handleAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.NotificationMVC.NotificationsActionsHandlers.cleanUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsActionsHandlers"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.NotificationMVC.NotificationsActionsHandlers.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, typeID, entityID, actionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsActionsHandlers"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.NotificationMVC.NotificationsCounter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "notification.NotificationsCounter._CounterCollection"
  ]
}

**Additional Topics:** Statistics and Analytics, Social Features and Communication

### notification.NotificationMVC.NotificationsModel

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

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel._NotificationsModel__onNotificationRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, groupID, countOnce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel._NotificationsModel__setDisplayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.addNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.cleanUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.decrementNotifiedMessagesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, typeID, entityID, countOnlyOnce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.getDisplayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.getFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.getNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.getNotifiedMessagesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.hasNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.incrementNotifiedMessagesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, typeID, entityID, countOnlyOnce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.removeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.removeNotificationsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.resetNotifiedMessagesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.setListDisplayState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.setPopupsDisplayState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC.NotificationsModel.updateNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, entity, isStateChanged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC._NotificationMVC

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "cleanUp", 
    "getAlertController", 
    "getModel", 
    "handleAction", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### notification.NotificationMVC._NotificationMVC.cleanUp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC._NotificationMVC"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationMVC._NotificationMVC.getAlertController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC._NotificationMVC"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### notification.NotificationMVC._NotificationMVC.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC._NotificationMVC"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### notification.NotificationMVC._NotificationMVC.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC._NotificationMVC"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationMVC._NotificationMVC.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationMVC._NotificationMVC"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationMVC.g_instance

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_NotificationMVC__model", 
      "type": "notification.NotificationsModel.NotificationsModel"
    }, 
    {
      "name": "_NotificationMVC__alertsController", 
      "type": "notification.AlertController.AlertController"
    }, 
    {
      "name": "_NotificationMVC__unreadMessagesCounter", 
      "type": "notification.NotificationsCounter.NotificationsCounter"
    }, 
    {
      "name": "_NotificationMVC__firstEntry", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_NotificationMVC__actionsHandlers", 
      "type": "notification.actions_handlers.NotificationsActionsHandlers"
    }
  ], 
  "class": "notification.NotificationMVC._NotificationMVC"
}

**Additional Topics:** Social Features and Communication

## Relationships

- notification.NotificationMVC.AlertController - **INHERITS** -> notification.BaseMessagesController.BaseMessagesController (Runtime class __bases__)
- notification.NotificationMVC.AlertController - **DECLARES_METHOD** -> notification.NotificationMVC.AlertController.isAlertShowing (Runtime class dictionary)
- notification.NotificationMVC.AlertController - **DECLARES_METHOD** -> notification.NotificationMVC.AlertController.showAlertMessage (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.getFirstEntry (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.hasNotification (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.updateNotification (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.incrementNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_PROPERTY** -> notification.NotificationMVC.NotificationsModel.collection (Runtime property descriptor)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.cleanUp (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.decrementNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.removeNotificationsByType (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.setPopupsDisplayState (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.setListDisplayState (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.getNotification (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.removeNotification (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel._NotificationsModel__setDisplayState (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.getNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.addNotification (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.resetNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.setup (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel._NotificationsModel__onNotificationRemoved (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsModel.getDisplayState (Runtime class dictionary)
- notification.NotificationMVC.NotificationsCounter - **INHERITS** -> notification.NotificationsCounter._CounterCollection (Runtime class __bases__)
- notification.NotificationMVC.NotificationsActionsHandlers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationMVC.NotificationsActionsHandlers - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsActionsHandlers.cleanUp (Runtime class dictionary)
- notification.NotificationMVC.NotificationsActionsHandlers - **DECLARES_METHOD** -> notification.NotificationMVC.NotificationsActionsHandlers.handleAction (Runtime class dictionary)
- notification.NotificationMVC - **EXPOSES_RUNTIME_INSTANCE** -> notification.NotificationMVC._NotificationMVC (Instance found in module global namespace)
- notification.NotificationMVC._NotificationMVC - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationMVC._NotificationMVC - **DECLARES_METHOD** -> notification.NotificationMVC._NotificationMVC.initialize (Runtime class dictionary)
- notification.NotificationMVC._NotificationMVC - **DECLARES_METHOD** -> notification.NotificationMVC._NotificationMVC.cleanUp (Runtime class dictionary)
- notification.NotificationMVC._NotificationMVC - **DECLARES_METHOD** -> notification.NotificationMVC._NotificationMVC.getAlertController (Runtime class dictionary)
- notification.NotificationMVC._NotificationMVC - **DECLARES_METHOD** -> notification.NotificationMVC._NotificationMVC.handleAction (Runtime class dictionary)
- notification.NotificationMVC._NotificationMVC - **DECLARES_METHOD** -> notification.NotificationMVC._NotificationMVC.getModel (Runtime class dictionary)