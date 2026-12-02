# fun_random.gui.shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.shared
- **Objects:** 10
- **Updated:** 2026-12-02 10:59:52

## Objects

### fun_random.gui.shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/shared/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EventBus", 
    "absolute_import", 
    "event_dispatcher", 
    "events", 
    "fun_system_factory", 
    "g_funEventBus", 
    "gui_items"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.shared.EventBus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_EventBus__handlers", 
    "_EventBus__restrictions", 
    "_EventBus__verify", 
    "_EventBus__verifyAsyncProcess", 
    "addListener", 
    "addRestriction", 
    "clear", 
    "handleEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.EventBus._EventBus__verify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.shared.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.EventBus._EventBus__verifyAsyncProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.shared.EventBus"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.shared.EventBus.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.shared.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.EventBus.addRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.shared.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.EventBus.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.shared.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.EventBus.handleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.shared.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.EventBus.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.shared.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.EventBus.removeRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.shared.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- fun_random.gui.shared - **IMPORTS** -> fun_random.gui.shared.gui_items (Runtime module namespace reference)
- fun_random.gui.shared - **IMPORTS** -> fun_random.gui.shared.fun_system_factory (Runtime module namespace reference)
- fun_random.gui.shared - **IMPORTS** -> fun_random.gui.shared.event_dispatcher (Runtime module namespace reference)
- fun_random.gui.shared.EventBus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.shared.EventBus - **DECLARES_METHOD** -> fun_random.gui.shared.EventBus.clear (Runtime class dictionary)
- fun_random.gui.shared.EventBus - **DECLARES_METHOD** -> fun_random.gui.shared.EventBus.addListener (Runtime class dictionary)
- fun_random.gui.shared.EventBus - **DECLARES_METHOD** -> fun_random.gui.shared.EventBus.handleEvent (Runtime class dictionary)
- fun_random.gui.shared.EventBus - **DECLARES_METHOD** -> fun_random.gui.shared.EventBus.removeRestriction (Runtime class dictionary)
- fun_random.gui.shared.EventBus - **DECLARES_METHOD** -> fun_random.gui.shared.EventBus.removeListener (Runtime class dictionary)
- fun_random.gui.shared.EventBus - **DECLARES_METHOD** -> fun_random.gui.shared.EventBus.addRestriction (Runtime class dictionary)
- fun_random.gui.shared.EventBus - **DECLARES_METHOD** -> fun_random.gui.shared.EventBus._EventBus__verifyAsyncProcess (Runtime class dictionary)
- fun_random.gui.shared.EventBus - **DECLARES_METHOD** -> fun_random.gui.shared.EventBus._EventBus__verify (Runtime class dictionary)
- fun_random.gui.shared - **IMPORTS** -> fun_random.gui.shared.events (Runtime module namespace reference)