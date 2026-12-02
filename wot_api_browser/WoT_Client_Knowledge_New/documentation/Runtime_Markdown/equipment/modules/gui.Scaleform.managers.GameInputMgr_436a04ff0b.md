# gui.Scaleform.managers.GameInputMgr

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.Scaleform.managers.GameInputMgr
- **Objects:** 25
- **Updated:** 2026-12-02 11:03:46

## Objects

### gui.Scaleform.managers.GameInputMgr

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/managers/GameInputMgr.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CommandMapping", 
    "Event", 
    "GameInputManagerMeta", 
    "GameInputMgr", 
    "Keys", 
    "LOG_DEBUG", 
    "PROTO_TYPE", 
    "_KEY_DOWN", 
    "_KEY_ESCAPE", 
    "_KEY_UP", 
    "absolute_import", 
    "getScaleformKey", 
    "proto_getter", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.GameInputMgr.Event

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

**Additional Topics:** User Interface, Events and Handlers, Controls and Input

### gui.Scaleform.managers.GameInputMgr.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.Event"
}

**Additional Topics:** User Interface, Events and Handlers, Controls and Input

### gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_addKeyHandlerS", 
    "as_clearKeyHandlerS", 
    "handleGlobalKeyEvent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta.as_addKeyHandlerS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta"
}

**Additional Topics:** User Interface, Events and Handlers, Controls and Input

### gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta.as_clearKeyHandlerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyCode, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta"
}

**Additional Topics:** User Interface, Events and Handlers, Controls and Input

### gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta.handleGlobalKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyCode, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta"
}

**Additional Topics:** User Interface, Controls and Input, Events and Handlers

### gui.Scaleform.managers.GameInputMgr.GameInputMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_clearChatKeyHandlers", 
    "_dispose", 
    "_getCurrentChatKey", 
    "_populate", 
    "_setupChatKeyHandlers", 
    "addEscapeListener", 
    "bwProto", 
    "handleGlobalKeyEvent", 
    "removeEscapeListener", 
    "updateChatKeyHandlers"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.GameInputManagerMeta.GameInputManagerMeta"
  ]
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.GameInputMgr.GameInputMgr._clearChatKeyHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

**Additional Topics:** User Interface, Events and Handlers, Controls and Input, Social Features and Communication

### gui.Scaleform.managers.GameInputMgr.GameInputMgr._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.GameInputMgr.GameInputMgr._getCurrentChatKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

**Additional Topics:** User Interface, Controls and Input, Social Features and Communication

### gui.Scaleform.managers.GameInputMgr.GameInputMgr._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.GameInputMgr.GameInputMgr._setupChatKeyHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

**Additional Topics:** User Interface, Events and Handlers, Controls and Input, Social Features and Communication

### gui.Scaleform.managers.GameInputMgr.GameInputMgr.addEscapeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

**Additional Topics:** User Interface, Events and Handlers, Controls and Input

### gui.Scaleform.managers.GameInputMgr.GameInputMgr.handleGlobalKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyCode, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

**Additional Topics:** User Interface, Controls and Input, Events and Handlers

### gui.Scaleform.managers.GameInputMgr.GameInputMgr.removeEscapeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

**Additional Topics:** User Interface, Events and Handlers, Controls and Input

### gui.Scaleform.managers.GameInputMgr.GameInputMgr.updateChatKeyHandlers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.GameInputMgr"
}

**Additional Topics:** User Interface, Events and Handlers, Controls and Input, Social Features and Communication

### gui.Scaleform.managers.GameInputMgr.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Controls and Input, Logging and Diagnostics

### gui.Scaleform.managers.GameInputMgr.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.GameInputMgr._KEY_DOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

keyDown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.GameInputMgr._KEY_ESCAPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

27

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.GameInputMgr._KEY_UP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

keyUp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.GameInputMgr.getScaleformKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bigworldKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.GameInputMgr.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.GameInputMgr.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.GameInputMgr.proto_getter"
}

**Additional Topics:** User Interface, Controls and Input

## Relationships

- gui.Scaleform.managers.GameInputMgr.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr - **INHERITS** -> gui.Scaleform.framework.entities.abstract.GameInputManagerMeta.GameInputManagerMeta (Runtime class __bases__)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.GameInputMgr.updateChatKeyHandlers (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.GameInputMgr.addEscapeListener (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.GameInputMgr._setupChatKeyHandlers (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.GameInputMgr._populate (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.GameInputMgr._dispose (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.GameInputMgr._clearChatKeyHandlers (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.GameInputMgr.handleGlobalKeyEvent (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.GameInputMgr.removeEscapeListener (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.GameInputMgr._getCurrentChatKey (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta.handleGlobalKeyEvent (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta.as_clearKeyHandlerS (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.GameInputManagerMeta.as_addKeyHandlerS (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.managers.GameInputMgr.Event - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.Event.clear (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.managers.GameInputMgr.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.managers.GameInputMgr.proto_getter - **DECLARES_METHOD** -> gui.Scaleform.managers.GameInputMgr.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.managers.GameInputMgr - **IMPORTS** -> CommandMapping (Runtime module namespace reference)