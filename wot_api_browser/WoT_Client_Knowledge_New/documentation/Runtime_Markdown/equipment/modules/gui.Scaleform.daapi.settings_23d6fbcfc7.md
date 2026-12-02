# gui.Scaleform.daapi.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.Scaleform.daapi.settings
- **Objects:** 2
- **Updated:** 2026-12-02 11:00:41

## Objects

### gui.Scaleform.daapi.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/settings/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BUTTON_LINKAGES", 
    "absolute_import", 
    "config", 
    "views"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.settings.BUTTON_LINKAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BUTTON_BLACK", 
    "BUTTON_LINK", 
    "BUTTON_NORMAL", 
    "BUTTON_RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.Scaleform.daapi.settings.BUTTON_LINKAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.settings - **IMPORTS** -> gui.Scaleform.daapi.settings.views (Runtime module namespace reference)
- gui.Scaleform.daapi.settings - **IMPORTS** -> gui.Scaleform.daapi.settings.config (Runtime module namespace reference)