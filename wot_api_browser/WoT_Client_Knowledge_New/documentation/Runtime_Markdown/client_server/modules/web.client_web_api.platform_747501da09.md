# web.client_web_api.platform

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.client_web_api.platform
- **Objects:** 20
- **Updated:** 2026-12-02 11:23:39

## Objects

### web.client_web_api.platform

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/client_web_api/platform/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "C2WHandler", 
    "IPublishPlatform", 
    "PlatformEventHandler", 
    "absolute_import", 
    "c2w", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.C2WHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.client_web_api.platform.C2WHandler._C2WHandler__cachePrevious

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.client_web_api.platform.C2WHandler._C2WHandler__hashedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.C2WHandler._C2WHandler__isDuplicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.client_web_api.platform.C2WHandler._sendWebEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.C2WHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.client_web_api.platform.C2WHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.client_web_api.platform.C2WHandler.preventIdentical

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.platform.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.IPublishPlatform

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.IPublishPlatform.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.IPublishPlatform"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.IPublishPlatform.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.IPublishPlatform"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.IPublishPlatform.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.IPublishPlatform"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.IPublishPlatform.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.IPublishPlatform"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.PlatformEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PlatformEventHandler__onOverlay", 
    "_PlatformEventHandler__onPayment", 
    "_PlatformEventHandler__platform", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.PlatformEventHandler._PlatformEventHandler__onOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.PlatformEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.PlatformEventHandler._PlatformEventHandler__onPayment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.PlatformEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.PlatformEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.PlatformEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.PlatformEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.platform.PlatformEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.platform.c2w

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- web.client_web_api.platform - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.client_web_api.platform.PlatformEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.platform.PlatformEventHandler - **DECLARES_METHOD** -> web.client_web_api.platform.PlatformEventHandler.fini (Runtime class dictionary)
- web.client_web_api.platform.PlatformEventHandler - **DECLARES_METHOD** -> web.client_web_api.platform.PlatformEventHandler._PlatformEventHandler__onOverlay (Runtime class dictionary)
- web.client_web_api.platform.PlatformEventHandler - **DECLARES_METHOD** -> web.client_web_api.platform.PlatformEventHandler.init (Runtime class dictionary)
- web.client_web_api.platform.PlatformEventHandler - **DECLARES_METHOD** -> web.client_web_api.platform.PlatformEventHandler._PlatformEventHandler__onPayment (Runtime class dictionary)
- web.client_web_api.platform.C2WHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.platform.C2WHandler - **DECLARES_PROPERTY** -> web.client_web_api.platform.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.platform.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.platform.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.platform.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.platform.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.platform.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.platform.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.platform.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.platform.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.platform.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.platform.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.platform.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.platform.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.platform - **IMPORTS** -> typing (Runtime module namespace reference)
- web.client_web_api.platform.IPublishPlatform - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.platform.IPublishPlatform - **DECLARES_METHOD** -> web.client_web_api.platform.IPublishPlatform.fini (Runtime class dictionary)
- web.client_web_api.platform.IPublishPlatform - **DECLARES_METHOD** -> web.client_web_api.platform.IPublishPlatform.isInited (Runtime class dictionary)
- web.client_web_api.platform.IPublishPlatform - **DECLARES_METHOD** -> web.client_web_api.platform.IPublishPlatform.init (Runtime class dictionary)
- web.client_web_api.platform.IPublishPlatform - **DECLARES_METHOD** -> web.client_web_api.platform.IPublishPlatform.isConnected (Runtime class dictionary)