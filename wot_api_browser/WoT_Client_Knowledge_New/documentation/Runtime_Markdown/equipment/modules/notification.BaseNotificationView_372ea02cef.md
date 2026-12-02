# notification.BaseNotificationView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/notification.BaseNotificationView
- **Objects:** 8
- **Updated:** 2026-12-02 11:22:05

## Objects

### notification.BaseNotificationView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/BaseNotificationView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseNotificationView", 
    "LOG_ERROR", 
    "_NOT_ID_TUPLE_INDEX", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.BaseNotificationView.BaseNotificationView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getFlashID", 
    "_getNotificationID", 
    "cleanUp", 
    "setModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.BaseNotificationView.BaseNotificationView._getFlashID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificationInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.BaseNotificationView.BaseNotificationView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.BaseNotificationView.BaseNotificationView._getNotificationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.BaseNotificationView.BaseNotificationView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.BaseNotificationView.BaseNotificationView.cleanUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.BaseNotificationView.BaseNotificationView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.BaseNotificationView.BaseNotificationView.setModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.BaseNotificationView.BaseNotificationView"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### notification.BaseNotificationView.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.BaseNotificationView._NOT_ID_TUPLE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- notification.BaseNotificationView.BaseNotificationView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.BaseNotificationView.BaseNotificationView - **DECLARES_METHOD** -> notification.BaseNotificationView.BaseNotificationView.cleanUp (Runtime class dictionary)
- notification.BaseNotificationView.BaseNotificationView - **DECLARES_METHOD** -> notification.BaseNotificationView.BaseNotificationView.setModel (Runtime class dictionary)
- notification.BaseNotificationView.BaseNotificationView - **DECLARES_METHOD** -> notification.BaseNotificationView.BaseNotificationView._getNotificationID (Runtime class dictionary)
- notification.BaseNotificationView.BaseNotificationView - **DECLARES_METHOD** -> notification.BaseNotificationView.BaseNotificationView._getFlashID (Runtime class dictionary)