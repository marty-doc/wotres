# last_stand.gui.shared.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.shared.utils
- **Objects:** 7
- **Updated:** 2026-12-02 11:21:36

## Objects

### last_stand.gui.shared.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/shared/utils/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "absolute_import", 
    "adisp_async", 
    "checkAbilities", 
    "findMarkerEntity", 
    "future_async", 
    "getLSConsumables", 
    "performance_analyzer", 
    "showAbilitiesIncompleteConfirm", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.shared.utils.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### last_stand.gui.shared.utils.checkAbilities

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.shared.utils.findMarkerEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Battle Interface and HUD

### last_stand.gui.shared.utils.getLSConsumables

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.shared.utils.showAbilitiesIncompleteConfirm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.shared.utils.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- last_stand.gui.shared.utils - **IMPORTS** -> last_stand.gui.shared.utils.performance_analyzer (Runtime module namespace reference)
- last_stand.gui.shared.utils - **IMPORTS** -> wg_async (Runtime module namespace reference)
- last_stand.gui.shared.utils - **IMPORTS** -> BigWorld (Runtime module namespace reference)