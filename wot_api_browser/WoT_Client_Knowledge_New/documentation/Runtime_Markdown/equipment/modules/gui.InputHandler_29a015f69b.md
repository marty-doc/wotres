# gui.InputHandler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.InputHandler
- **Objects:** 6
- **Updated:** 2026-12-02 11:00:40

## Objects

### gui.InputHandler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/InputHandler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Event", 
    "_InputHandler", 
    "absolute_import", 
    "g_instance"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Controls and Input

### gui.InputHandler._InputHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "handleKeyEvent", 
    "onKeyDown", 
    "onKeyUp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Controls and Input

### gui.InputHandler._InputHandler.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.InputHandler._InputHandler"
}

**Additional Topics:** Events and Handlers, Controls and Input, User Interface

### gui.InputHandler._InputHandler.onKeyDown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.InputHandler._InputHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Controls and Input

### gui.InputHandler._InputHandler.onKeyUp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.InputHandler._InputHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Controls and Input

### gui.InputHandler.g_instance

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "onKeyUp", 
      "type": "Event.Event"
    }, 
    {
      "name": "onKeyDown", 
      "type": "Event.Event"
    }
  ], 
  "class": "gui.InputHandler._InputHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Controls and Input

## Relationships

- gui.InputHandler._InputHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.InputHandler._InputHandler - **DECLARES_METHOD** -> gui.InputHandler._InputHandler.handleKeyEvent (Runtime class dictionary)
- gui.InputHandler._InputHandler - **DECLARES_METHOD** -> gui.InputHandler._InputHandler.onKeyUp (Runtime class dictionary)
- gui.InputHandler._InputHandler - **DECLARES_METHOD** -> gui.InputHandler._InputHandler.onKeyDown (Runtime class dictionary)
- gui.InputHandler - **EXPOSES_RUNTIME_INSTANCE** -> gui.InputHandler._InputHandler (Instance found in module global namespace)
- gui.InputHandler - **IMPORTS** -> Event (Runtime module namespace reference)