# notification.AlertController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/notification.AlertController
- **Objects:** 15
- **Updated:** 2026-12-02 11:22:05

## Objects

### notification.AlertController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/AlertController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AlertController", 
    "BaseMessagesController", 
    "DialogsInterface", 
    "Event", 
    "SystemMessageMeta", 
    "absolute_import", 
    "adisp_process"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.AlertController.AlertController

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.AlertController.AlertController.isAlertShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.AlertController.AlertController"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.AlertController.AlertController.showAlertMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.AlertController.AlertController"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.AlertController.BaseMessagesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "cleanUp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.AlertController.BaseMessagesController.cleanUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.AlertController.BaseMessagesController"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.AlertController.SystemMessageMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "cleanUp", 
    "getCancelLabel", 
    "getEventType", 
    "getMessageObject", 
    "getSettings", 
    "getTitle", 
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.IDialogMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### notification.AlertController.SystemMessageMeta.cleanUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### notification.AlertController.SystemMessageMeta.getCancelLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### notification.AlertController.SystemMessageMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.AlertController.SystemMessageMeta.getMessageObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### notification.AlertController.SystemMessageMeta.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, Social Features and Communication

### notification.AlertController.SystemMessageMeta.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### notification.AlertController.SystemMessageMeta.getViewScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### notification.AlertController.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

## Relationships

- notification.AlertController.AlertController - **INHERITS** -> notification.BaseMessagesController.BaseMessagesController (Runtime class __bases__)
- notification.AlertController.AlertController - **DECLARES_METHOD** -> notification.AlertController.AlertController.isAlertShowing (Runtime class dictionary)
- notification.AlertController.AlertController - **DECLARES_METHOD** -> notification.AlertController.AlertController.showAlertMessage (Runtime class dictionary)
- notification.AlertController.BaseMessagesController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.AlertController.BaseMessagesController - **DECLARES_METHOD** -> notification.AlertController.BaseMessagesController.cleanUp (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.IDialogMeta (Runtime class __bases__)
- notification.AlertController.SystemMessageMeta - **DECLARES_METHOD** -> notification.AlertController.SystemMessageMeta.getMessageObject (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta - **DECLARES_METHOD** -> notification.AlertController.SystemMessageMeta.getEventType (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta - **DECLARES_METHOD** -> notification.AlertController.SystemMessageMeta.getCancelLabel (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta - **DECLARES_METHOD** -> notification.AlertController.SystemMessageMeta.getSettings (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta - **DECLARES_METHOD** -> notification.AlertController.SystemMessageMeta.getViewScopeType (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta - **DECLARES_METHOD** -> notification.AlertController.SystemMessageMeta.cleanUp (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta - **DECLARES_METHOD** -> notification.AlertController.SystemMessageMeta.getTitle (Runtime class dictionary)
- notification.AlertController - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- notification.AlertController - **IMPORTS** -> Event (Runtime module namespace reference)