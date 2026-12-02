# frameworks_common.state_machine.validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks_common.state_machine.validator
- **Objects:** 6
- **Updated:** 2026-12-02 10:59:00

## Objects

### frameworks_common.state_machine.validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/frameworks_common/state_machine/validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "StateMachineError", 
    "_states", 
    "_validateInitialState", 
    "_validateState", 
    "_validateTransition", 
    "absolute_import", 
    "typing", 
    "validate", 
    "visitor"
  ]
}

### frameworks_common.state_machine.validator.StateMachineError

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

### frameworks_common.state_machine.validator._validateInitialState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Security and Validation

### frameworks_common.state_machine.validator._validateState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state, machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Security and Validation

### frameworks_common.state_machine.validator._validateTransition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Security and Validation

### frameworks_common.state_machine.validator.validate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Security and Validation

## Relationships

- frameworks_common.state_machine.validator - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- frameworks_common.state_machine.validator - **IMPORTS** -> frameworks_common.state_machine.states (Runtime module namespace reference)
- frameworks_common.state_machine.validator - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks_common.state_machine.validator.StateMachineError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)