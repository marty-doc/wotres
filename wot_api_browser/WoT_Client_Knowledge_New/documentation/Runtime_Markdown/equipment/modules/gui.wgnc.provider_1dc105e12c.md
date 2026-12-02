# gui.wgnc.provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.provider
- **Objects:** 36
- **Updated:** 2026-12-02 11:18:04

## Objects

### gui.wgnc.provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "ParseError", 
    "ReprInjector", 
    "ValidationError", 
    "_NotificationVO", 
    "_WGNCProvider", 
    "fromSection", 
    "fromString", 
    "g_instance", 
    "g_wgncEvents", 
    "time"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.provider.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.provider.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgnc.provider.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.provider.ParseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.provider.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.provider.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider.ReprInjector"
}

**Additional Topics:** User Interface

### gui.wgnc.provider.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider.ReprInjector"
}

**Additional Topics:** User Interface

### gui.wgnc.provider.ValidationError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** User Interface, Security and Validation

### gui.wgnc.provider._NotificationVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "actions", 
    "clear", 
    "client", 
    "getItemByName", 
    "getItemByType", 
    "getProxyItemByType", 
    "invoke", 
    "isActive", 
    "items", 
    "marked", 
    "notID", 
    "order", 
    "proxyDataItems", 
    "showAll", 
    "showItem", 
    "ttl", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.provider._NotificationVO.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.provider._NotificationVO.getItemByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.provider._NotificationVO.getItemByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.provider._NotificationVO.getProxyItemByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.provider._NotificationVO.invoke

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.provider._NotificationVO.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.provider._NotificationVO.showAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.provider._NotificationVO.showItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.provider._NotificationVO.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

**Additional Topics:** User Interface, Security and Validation, Social Features and Communication

### gui.wgnc.provider._WGNCProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_WGNCProvider__isEnabled", 
    "_WGNCProvider__makeAndShow", 
    "_WGNCProvider__nots", 
    "_WGNCProvider__onItemActionFired", 
    "_WGNCProvider__pending", 
    "clear", 
    "doAction", 
    "fromSection", 
    "fromXmlString", 
    "getMarkedNots", 
    "getNotItemByName", 
    "getNotItemByType", 
    "getNotMarkedNots", 
    "setEnabled", 
    "setNotsAsMarked", 
    "showNoMarkedNots", 
    "showNotItemByName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider._WGNCProvider__makeAndShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID, ttl, actionsHolder, guiItemsHolder, proxyDataHolder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider._WGNCProvider__onItemActionFired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID, actionNames, actorName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider.fromSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.wgnc.provider._WGNCProvider.fromXmlString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider.getMarkedNots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider.getNotItemByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider.getNotItemByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider.getNotMarkedNots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider.setNotsAsMarked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider.showNoMarkedNots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider._WGNCProvider.showNotItemByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

**Additional Topics:** User Interface

### gui.wgnc.provider.fromSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.wgnc.provider.fromString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xml)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.wgnc.provider.ValidationError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.provider.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.provider.ReprInjector - **DECLARES_METHOD** -> gui.wgnc.provider.ReprInjector.simple (Runtime class dictionary)
- gui.wgnc.provider.ReprInjector - **DECLARES_METHOD** -> gui.wgnc.provider.ReprInjector.withParent (Runtime class dictionary)
- gui.wgnc.provider.ParseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.provider._WGNCProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider.fromXmlString (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider.getNotItemByType (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider.setEnabled (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider.getMarkedNots (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider._WGNCProvider__makeAndShow (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider.getNotItemByName (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider.setNotsAsMarked (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider._WGNCProvider__onItemActionFired (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider.fromSection (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider.clear (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider.getNotMarkedNots (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider.doAction (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider.showNoMarkedNots (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider - **DECLARES_METHOD** -> gui.wgnc.provider._WGNCProvider.showNotItemByName (Runtime class dictionary)
- gui.wgnc.provider - **IMPORTS** -> time (Runtime module namespace reference)
- gui.wgnc.provider._NotificationVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.provider._NotificationVO - **DECLARES_METHOD** -> gui.wgnc.provider._NotificationVO.invoke (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO - **DECLARES_METHOD** -> gui.wgnc.provider._NotificationVO.getItemByType (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO - **DECLARES_METHOD** -> gui.wgnc.provider._NotificationVO.getProxyItemByType (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO - **DECLARES_METHOD** -> gui.wgnc.provider._NotificationVO.clear (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO - **DECLARES_METHOD** -> gui.wgnc.provider._NotificationVO.getItemByName (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO - **DECLARES_METHOD** -> gui.wgnc.provider._NotificationVO.showItem (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO - **DECLARES_METHOD** -> gui.wgnc.provider._NotificationVO.isActive (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO - **DECLARES_METHOD** -> gui.wgnc.provider._NotificationVO.showAll (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO - **DECLARES_METHOD** -> gui.wgnc.provider._NotificationVO.validate (Runtime class dictionary)
- gui.wgnc.provider - **IMPORTS** -> BigWorld (Runtime module namespace reference)