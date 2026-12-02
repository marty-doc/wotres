# gui.wgnc.image_notification_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.image_notification_helper
- **Objects:** 22
- **Updated:** 2026-12-02 11:18:04

## Objects

### gui.wgnc.image_notification_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/image_notification_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CallbackDelayer", 
    "R", 
    "SystemMessages", 
    "WebImageHelper", 
    "_logger", 
    "_packImageBlock", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "getTextureLinkByID", 
    "getWebCache", 
    "logging", 
    "showPaymentMethodLinkNotification", 
    "showPaymentMethodUnlinkNotification"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.image_notification_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.image_notification_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.image_notification_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.image_notification_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, User Interface

### gui.wgnc.image_notification_helper.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.image_notification_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.image_notification_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Social Features and Communication

### gui.wgnc.image_notification_helper.WebImageHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_WebImageHelper__DEFAULT_TIMEOUT", 
    "_WebImageHelper__callMethod", 
    "_WebImageHelper__callbackDelayer", 
    "_WebImageHelper__callbackMethod", 
    "_WebImageHelper__defLocalDirPath", 
    "_WebImageHelper__imageUrl", 
    "_WebImageHelper__onTimer", 
    "_WebImageHelper__stop", 
    "_WebImageHelper__webCache", 
    "getLocalPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.WebImageHelper._WebImageHelper__callMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, localPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.image_notification_helper.WebImageHelper"
}

**Additional Topics:** Client-Server Communication, User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.WebImageHelper._WebImageHelper__onTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.image_notification_helper.WebImageHelper"
}

**Additional Topics:** User Interface, Social Features and Communication, Timers and Scheduling

### gui.wgnc.image_notification_helper.WebImageHelper._WebImageHelper__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.image_notification_helper.WebImageHelper"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.WebImageHelper.getLocalPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.image_notification_helper.WebImageHelper"
}

**Additional Topics:** File System and Packages, User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper._logger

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

### gui.wgnc.image_notification_helper._packImageBlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imagePath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.wgnc.image_notification_helper.getTextureLinkByID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Graphics and Rendering, Social Features and Communication

### gui.wgnc.image_notification_helper.getWebCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.showPaymentMethodLinkNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.image_notification_helper.showPaymentMethodUnlinkNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- gui.wgnc.image_notification_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.wgnc.image_notification_helper.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.wgnc.image_notification_helper.CallbackDelayer - **DECLARES_METHOD** -> gui.wgnc.image_notification_helper.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.wgnc.image_notification_helper.CallbackDelayer - **DECLARES_METHOD** -> gui.wgnc.image_notification_helper.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.wgnc.image_notification_helper.CallbackDelayer - **DECLARES_METHOD** -> gui.wgnc.image_notification_helper.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.wgnc.image_notification_helper.CallbackDelayer - **DECLARES_METHOD** -> gui.wgnc.image_notification_helper.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.wgnc.image_notification_helper.CallbackDelayer - **DECLARES_METHOD** -> gui.wgnc.image_notification_helper.CallbackDelayer.destroy (Runtime class dictionary)
- gui.wgnc.image_notification_helper.CallbackDelayer - **DECLARES_METHOD** -> gui.wgnc.image_notification_helper.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.wgnc.image_notification_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgnc.image_notification_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.wgnc.image_notification_helper - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.wgnc.image_notification_helper.WebImageHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.image_notification_helper.WebImageHelper - **DECLARES_METHOD** -> gui.wgnc.image_notification_helper.WebImageHelper._WebImageHelper__onTimer (Runtime class dictionary)
- gui.wgnc.image_notification_helper.WebImageHelper - **DECLARES_METHOD** -> gui.wgnc.image_notification_helper.WebImageHelper.getLocalPath (Runtime class dictionary)
- gui.wgnc.image_notification_helper.WebImageHelper - **DECLARES_METHOD** -> gui.wgnc.image_notification_helper.WebImageHelper._WebImageHelper__callMethod (Runtime class dictionary)
- gui.wgnc.image_notification_helper.WebImageHelper - **DECLARES_METHOD** -> gui.wgnc.image_notification_helper.WebImageHelper._WebImageHelper__stop (Runtime class dictionary)