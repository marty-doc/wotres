# gui.pet_system.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.pet_system.constants
- **Objects:** 6
- **Updated:** 2026-12-02 11:14:49

## Objects

### gui.pet_system.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/pet_system/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "EVENT_NAME_FORMAT", 
    "PET_NAME_FORMAT", 
    "PS_PDATA_KEYS", 
    "PetPlaceName", 
    "StorageStateKey"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.constants.EVENT_NAME_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

event_{0:d}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.pet_system.constants.PET_NAME_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

petName_{0:d}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.constants.PS_PDATA_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVE_BONUS", 
    "ACTIVE_EVENT", 
    "ACTIVE_PETID", 
    "ACTIVE_STATE_BEHAVIOR", 
    "APPLIED_BONUSES", 
    "BONUS", 
    "EVENTS_DATA", 
    "SELECTED_NAME", 
    "STORAGE", 
    "SYNERGY_FIRST_CLICK", 
    "SYNERGY_LEVEL", 
    "SYNERGY_POINTS", 
    "SYNERGY_STORAGE", 
    "UNLOCKED_PETS_IDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.constants.PetPlaceName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.pet_system.constants.StorageStateKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "LOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.pet_system.constants.PS_PDATA_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.constants.StorageStateKey - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.constants.PetPlaceName - **INHERITS** -> __builtin__.object (Runtime class __bases__)