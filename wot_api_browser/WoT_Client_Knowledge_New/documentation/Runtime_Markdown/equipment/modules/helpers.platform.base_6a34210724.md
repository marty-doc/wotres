# helpers.platform.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.platform.base
- **Objects:** 17
- **Updated:** 2026-12-02 11:18:18

## Objects

### helpers.platform.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/platform/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BasePublishPlatform", 
    "Event", 
    "EventManager", 
    "IPublishPlatform", 
    "absolute_import"
  ]
}

**Additional Topics:** Platform and System Integration

### helpers.platform.base.BasePublishPlatform

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BasePublishPlatform__eventMgr", 
    "fini", 
    "init", 
    "isConnected", 
    "isInited", 
    "onOverlay", 
    "onPayment"
  ], 
  "bases": [
    "skeletons.helpers.platform.IPublishPlatform"
  ]
}

**Additional Topics:** Platform and System Integration

### helpers.platform.base.BasePublishPlatform.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.base.BasePublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.base.BasePublishPlatform.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.base.BasePublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.base.BasePublishPlatform.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.base.BasePublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.base.BasePublishPlatform.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.base.BasePublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.base.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### helpers.platform.base.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.base.Event"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### helpers.platform.base.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### helpers.platform.base.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.base.EventManager"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### helpers.platform.base.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.platform.base.EventManager"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### helpers.platform.base.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.base.EventManager"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### helpers.platform.base.IPublishPlatform

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "init", 
    "isConnected", 
    "isInited", 
    "onOverlay", 
    "onPayment"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### helpers.platform.base.IPublishPlatform.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.base.IPublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.base.IPublishPlatform.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.base.IPublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.base.IPublishPlatform.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.base.IPublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.base.IPublishPlatform.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.base.IPublishPlatform"
}

**Additional Topics:** Platform and System Integration

## Relationships

- helpers.platform.base.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.platform.base.EventManager - **DECLARES_PROPERTY** -> helpers.platform.base.EventManager.hasAnyListener (Runtime property descriptor)
- helpers.platform.base.EventManager - **DECLARES_METHOD** -> helpers.platform.base.EventManager.clear (Runtime class dictionary)
- helpers.platform.base.EventManager - **DECLARES_METHOD** -> helpers.platform.base.EventManager.register (Runtime class dictionary)
- helpers.platform.base.BasePublishPlatform - **INHERITS** -> skeletons.helpers.platform.IPublishPlatform (Runtime class __bases__)
- helpers.platform.base.BasePublishPlatform - **DECLARES_METHOD** -> helpers.platform.base.BasePublishPlatform.fini (Runtime class dictionary)
- helpers.platform.base.BasePublishPlatform - **DECLARES_METHOD** -> helpers.platform.base.BasePublishPlatform.isInited (Runtime class dictionary)
- helpers.platform.base.BasePublishPlatform - **DECLARES_METHOD** -> helpers.platform.base.BasePublishPlatform.init (Runtime class dictionary)
- helpers.platform.base.BasePublishPlatform - **DECLARES_METHOD** -> helpers.platform.base.BasePublishPlatform.isConnected (Runtime class dictionary)
- helpers.platform.base.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- helpers.platform.base.Event - **DECLARES_METHOD** -> helpers.platform.base.Event.clear (Runtime class dictionary)
- helpers.platform.base.IPublishPlatform - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.platform.base.IPublishPlatform - **DECLARES_METHOD** -> helpers.platform.base.IPublishPlatform.fini (Runtime class dictionary)
- helpers.platform.base.IPublishPlatform - **DECLARES_METHOD** -> helpers.platform.base.IPublishPlatform.isInited (Runtime class dictionary)
- helpers.platform.base.IPublishPlatform - **DECLARES_METHOD** -> helpers.platform.base.IPublishPlatform.init (Runtime class dictionary)
- helpers.platform.base.IPublishPlatform - **DECLARES_METHOD** -> helpers.platform.base.IPublishPlatform.isConnected (Runtime class dictionary)