# gui.shared.notifications

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.notifications
- **Objects:** 11
- **Updated:** 2026-12-02 11:17:07

## Objects

### gui.shared.notifications

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/notifications.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IS_DEVELOPMENT", 
    "NC_MESSAGE_PRIORITY", 
    "NotificationGroup", 
    "NotificationGuiSettings", 
    "NotificationPriorityLevel", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.notifications.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.notifications.NC_MESSAGE_PRIORITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "ORDER"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.notifications.NotificationGroup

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

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.notifications.NotificationGuiSettings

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

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.notifications.NotificationGuiSettings._NotificationGuiSettings__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.notifications.NotificationGuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Security and Validation, Social Features and Communication

### gui.shared.notifications.NotificationGuiSettings.getCustomEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.notifications.NotificationGuiSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### gui.shared.notifications.NotificationGuiSettings.setCustomEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.notifications.NotificationGuiSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### gui.shared.notifications.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.notifications.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.notifications.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.notifications._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Social Features and Communication

## Relationships

- gui.shared.notifications - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.notifications - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.notifications.NotificationGuiSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.notifications.NotificationGuiSettings - **DECLARES_METHOD** -> gui.shared.notifications.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- gui.shared.notifications.NotificationGuiSettings - **DECLARES_METHOD** -> gui.shared.notifications.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- gui.shared.notifications.NotificationGuiSettings - **DECLARES_METHOD** -> gui.shared.notifications.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- gui.shared.notifications.NotificationGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.notifications.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.notifications.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.shared.notifications.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)