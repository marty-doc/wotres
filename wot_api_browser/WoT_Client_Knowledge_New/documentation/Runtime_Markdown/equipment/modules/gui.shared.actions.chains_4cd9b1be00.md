# gui.shared.actions.chains

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.actions.chains
- **Objects:** 9
- **Updated:** 2026-12-02 11:16:24

## Objects

### gui.shared.actions.chains

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/actions/chains.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ActionsChain", 
    "BigWorld", 
    "Event", 
    "LOG_DEBUG", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.chains.ActionsChain

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ActionsChain__goToNextAction", 
    "_ActionsChain__tick", 
    "_ActionsChain__timeLoop", 
    "isActive", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.chains.ActionsChain._ActionsChain__goToNextAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.chains.ActionsChain"
}

**Additional Topics:** User Interface

### gui.shared.actions.chains.ActionsChain._ActionsChain__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.chains.ActionsChain"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.shared.actions.chains.ActionsChain._ActionsChain__timeLoop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.chains.ActionsChain"
}

**Additional Topics:** User Interface

### gui.shared.actions.chains.ActionsChain.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.chains.ActionsChain"
}

**Additional Topics:** User Interface

### gui.shared.actions.chains.ActionsChain.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.chains.ActionsChain"
}

**Additional Topics:** User Interface

### gui.shared.actions.chains.ActionsChain.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.chains.ActionsChain"
}

**Additional Topics:** User Interface

### gui.shared.actions.chains.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

## Relationships

- gui.shared.actions.chains - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.shared.actions.chains.ActionsChain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.actions.chains.ActionsChain - **DECLARES_METHOD** -> gui.shared.actions.chains.ActionsChain.stop (Runtime class dictionary)
- gui.shared.actions.chains.ActionsChain - **DECLARES_METHOD** -> gui.shared.actions.chains.ActionsChain._ActionsChain__timeLoop (Runtime class dictionary)
- gui.shared.actions.chains.ActionsChain - **DECLARES_METHOD** -> gui.shared.actions.chains.ActionsChain.start (Runtime class dictionary)
- gui.shared.actions.chains.ActionsChain - **DECLARES_METHOD** -> gui.shared.actions.chains.ActionsChain._ActionsChain__goToNextAction (Runtime class dictionary)
- gui.shared.actions.chains.ActionsChain - **DECLARES_METHOD** -> gui.shared.actions.chains.ActionsChain._ActionsChain__tick (Runtime class dictionary)
- gui.shared.actions.chains.ActionsChain - **DECLARES_PROPERTY** -> gui.shared.actions.chains.ActionsChain.isActive (Runtime property descriptor)
- gui.shared.actions.chains - **IMPORTS** -> BigWorld (Runtime module namespace reference)