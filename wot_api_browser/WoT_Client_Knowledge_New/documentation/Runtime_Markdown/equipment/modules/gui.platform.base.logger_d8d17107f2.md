# gui.platform.base.logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.platform.base.logger
- **Objects:** 3
- **Updated:** 2026-12-02 11:14:52

## Objects

### gui.platform.base.logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/base/logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT_NAME", 
    "adapters", 
    "getWithContext"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.platform.base.logger.DEFAULT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

PRC

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.platform.base.logger.getWithContext

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics, Platform and System Integration

## Relationships

- gui.platform.base.logger - **IMPORTS** -> helpers.log.adapters (Runtime module namespace reference)