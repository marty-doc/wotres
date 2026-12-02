# gui.impl.backport.backport_time_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.backport.backport_time_utils
- **Objects:** 3
- **Updated:** 2026-12-02 11:06:04

## Objects

### gui.impl.backport.backport_time_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/backport/backport_time_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "absolute_import", 
    "getTillTimeStringByRClass", 
    "text", 
    "time", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_time_utils.getTillTimeStringByRClass

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_time_utils.text

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- gui.impl.backport.backport_time_utils - **IMPORTS** -> time (Runtime module namespace reference)
- gui.impl.backport.backport_time_utils - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)