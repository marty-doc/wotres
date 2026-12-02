# tutorial.data.client_triggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/tutorial.data.client_triggers
- **Objects:** 19
- **Updated:** 2026-12-02 11:23:07

## Objects

### tutorial.data.client_triggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/data/client_triggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ClientTriggers", 
    "TUTORIAL_TRIGGER_TYPES", 
    "_COMPONENT_STATE_TRIGGERS", 
    "_ComponentState", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.client_triggers.ClientTriggers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "addActiveHint", 
    "checkState", 
    "clear", 
    "getNeededStates", 
    "getNeededTriggersForComponent", 
    "isStateChanged", 
    "removeActiveHint", 
    "removeActiveHints", 
    "setStates", 
    "updateRealState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.client_triggers.ClientTriggers.addActiveHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.client_triggers.ClientTriggers.checkState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.client_triggers.ClientTriggers.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.client_triggers.ClientTriggers.getNeededStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.client_triggers.ClientTriggers.getNeededTriggersForComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.data.client_triggers.ClientTriggers.isStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.client_triggers.ClientTriggers.removeActiveHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.client_triggers.ClientTriggers.removeActiveHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.client_triggers.ClientTriggers.setStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.client_triggers.ClientTriggers.updateRealState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers.ClientTriggers"
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.client_triggers.TUTORIAL_TRIGGER_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "CLICK_OUTSIDE_TYPE", 
    "CLICK_TYPE", 
    "DISABLED", 
    "ENABLED", 
    "ENABLED_CHANGE", 
    "ESCAPE", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.data.client_triggers._ComponentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getActualState", 
    "isStateChanged", 
    "updateState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.data.client_triggers._ComponentState.getActualState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers._ComponentState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.data.client_triggers._ComponentState.isStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers._ComponentState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.data.client_triggers._ComponentState.updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.client_triggers._ComponentState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.data.client_triggers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### tutorial.data.client_triggers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- tutorial.data.client_triggers - **IMPORTS** -> logging (Runtime module namespace reference)
- tutorial.data.client_triggers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.data.client_triggers.ClientTriggers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.client_triggers.ClientTriggers - **DECLARES_METHOD** -> tutorial.data.client_triggers.ClientTriggers.removeActiveHint (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers - **DECLARES_METHOD** -> tutorial.data.client_triggers.ClientTriggers.getNeededTriggersForComponent (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers - **DECLARES_METHOD** -> tutorial.data.client_triggers.ClientTriggers.clear (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers - **DECLARES_METHOD** -> tutorial.data.client_triggers.ClientTriggers.addActiveHint (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers - **DECLARES_METHOD** -> tutorial.data.client_triggers.ClientTriggers.getNeededStates (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers - **DECLARES_METHOD** -> tutorial.data.client_triggers.ClientTriggers.updateRealState (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers - **DECLARES_METHOD** -> tutorial.data.client_triggers.ClientTriggers.checkState (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers - **DECLARES_METHOD** -> tutorial.data.client_triggers.ClientTriggers.setStates (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers - **DECLARES_METHOD** -> tutorial.data.client_triggers.ClientTriggers.removeActiveHints (Runtime class dictionary)
- tutorial.data.client_triggers.ClientTriggers - **DECLARES_METHOD** -> tutorial.data.client_triggers.ClientTriggers.isStateChanged (Runtime class dictionary)
- tutorial.data.client_triggers._ComponentState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.client_triggers._ComponentState - **DECLARES_METHOD** -> tutorial.data.client_triggers._ComponentState.getActualState (Runtime class dictionary)
- tutorial.data.client_triggers._ComponentState - **DECLARES_METHOD** -> tutorial.data.client_triggers._ComponentState.updateState (Runtime class dictionary)
- tutorial.data.client_triggers._ComponentState - **DECLARES_METHOD** -> tutorial.data.client_triggers._ComponentState.isStateChanged (Runtime class dictionary)
- tutorial.data.client_triggers.TUTORIAL_TRIGGER_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)