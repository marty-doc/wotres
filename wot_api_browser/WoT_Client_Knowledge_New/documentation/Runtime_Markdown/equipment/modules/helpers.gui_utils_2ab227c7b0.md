# helpers.gui_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.gui_utils
- **Objects:** 6
- **Updated:** 2026-12-02 11:18:16

## Objects

### helpers.gui_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/gui_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GUI", 
    "Math", 
    "absolute_import", 
    "buildTexMapping", 
    "division", 
    "hexARGBToRGBAFloatColor", 
    "pixToClipVector2", 
    "setAnchor", 
    "setPixMode"
  ]
}

### helpers.gui_utils.buildTexMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (texCoords, texSize, fullTexSize)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.gui_utils.hexARGBToRGBAFloatColor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hexColor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.gui_utils.pixToClipVector2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pixVector)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.gui_utils.setAnchor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component, hor, vert)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.gui_utils.setPixMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

## Relationships

- helpers.gui_utils - **IMPORTS** -> GUI (Runtime module namespace reference)
- helpers.gui_utils - **IMPORTS** -> Math (Runtime module namespace reference)