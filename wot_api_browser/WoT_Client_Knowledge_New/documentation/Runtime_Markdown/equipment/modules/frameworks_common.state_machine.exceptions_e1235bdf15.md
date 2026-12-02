# frameworks_common.state_machine.exceptions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks_common.state_machine.exceptions
- **Objects:** 6
- **Updated:** 2026-12-02 10:59:00

## Objects

### frameworks_common.state_machine.exceptions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/frameworks_common/state_machine/exceptions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "NodeError", 
    "SoftException", 
    "StateError", 
    "StateMachineError", 
    "TransitionError", 
    "absolute_import"
  ]
}

**Additional Topics:** Logging and Diagnostics

### frameworks_common.state_machine.exceptions.NodeError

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

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### frameworks_common.state_machine.exceptions.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### frameworks_common.state_machine.exceptions.StateError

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

**Additional Topics:** Logging and Diagnostics

### frameworks_common.state_machine.exceptions.StateMachineError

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

**Additional Topics:** Logging and Diagnostics

### frameworks_common.state_machine.exceptions.TransitionError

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

**Additional Topics:** Logging and Diagnostics

## Relationships

- frameworks_common.state_machine.exceptions.StateError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.exceptions.StateMachineError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.exceptions.TransitionError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.exceptions.NodeError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.exceptions.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)