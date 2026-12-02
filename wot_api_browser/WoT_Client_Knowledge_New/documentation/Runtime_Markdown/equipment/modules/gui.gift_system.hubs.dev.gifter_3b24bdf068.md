# gui.gift_system.hubs.dev.gifter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.hubs.dev.gifter
- **Objects:** 18
- **Updated:** 2026-12-02 11:05:49

## Objects

### gui.gift_system.hubs.dev.gifter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/hubs/dev/gifter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GiftEventBaseGifter", 
    "GiftEventDevGifter", 
    "GifterResponseState", 
    "IDevMessagesPusher", 
    "_logger", 
    "adisp_process", 
    "logging", 
    "text_styles"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_GiftEventBaseGifter__doExternalRequest", 
    "_GiftEventBaseGifter__requestCtx", 
    "_GiftEventBaseGifter__responseCallback", 
    "_GiftEventBaseGifter__webController", 
    "_isRequestsEnabled", 
    "destroy", 
    "getActiveRequest", 
    "getRequestRestriction", 
    "sendGift"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.gifter.IGiftEventGifter"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter._GiftEventBaseGifter__doExternalRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter._isRequestsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.getActiveRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.getRequestRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.sendGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.gifter.GiftEventDevGifter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_formatMessage", 
    "sendGift"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.gifter.GiftEventDevGifter._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventDevGifter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.gifter.GiftEventDevGifter.sendGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventDevGifter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.gifter.GifterResponseState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CENTER_DISCONNECTED", 
    "REQUESTS_DISABLED", 
    "REQUEST_IN_PROGRESS", 
    "WEB_FAILURE", 
    "WEB_SUCCESS", 
    "WGCG_NOT_AVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.gifter.GifterResponseState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GifterResponseState"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.gifter.IDevMessagesPusher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_formatMessage", 
    "_pushClientMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.gifter.IDevMessagesPusher._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.gifter.IDevMessagesPusher"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.gifter.IDevMessagesPusher._pushClientMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.gifter.IDevMessagesPusher"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.gifter._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.gift_system.hubs.dev.gifter.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, User Interface

## Relationships

- gui.gift_system.hubs.dev.gifter.IDevMessagesPusher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.dev.gifter.IDevMessagesPusher - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.gifter.IDevMessagesPusher._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.IDevMessagesPusher - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.gifter.IDevMessagesPusher._pushClientMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.gift_system.hubs.dev.gifter.GifterResponseState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.gift_system.hubs.dev.gifter.GifterResponseState - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.gifter.GifterResponseState._member_type_ (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter - **INHERITS** -> gui.gift_system.hubs.base.gifter.IGiftEventGifter (Runtime class __bases__)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter._isRequestsEnabled (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter._GiftEventBaseGifter__doExternalRequest (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.getActiveRequest (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.destroy (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.sendGift (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.getRequestRestriction (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.gift_system.hubs.dev.gifter.GiftEventDevGifter - **INHERITS** -> gui.gift_system.hubs.base.gifter.GiftEventBaseGifter (Runtime class __bases__)
- gui.gift_system.hubs.dev.gifter.GiftEventDevGifter - **INHERITS** -> gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.gifter.GiftEventDevGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.gifter.GiftEventDevGifter._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventDevGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.gifter.GiftEventDevGifter.sendGift (Runtime class dictionary)