# gui.customization.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/gui.customization.constants
- **Objects:** 4
- **Updated:** 2026-12-02 11:04:55

## Objects

### gui.customization.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/customization/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "C11N_VIEW_IDS_THAT_SUSPEND_HIGHLIGHTER", 
    "CustomizationModeSource", 
    "CustomizationModes", 
    "R", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.constants.CustomizationModeSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BOTTOM_PANEL", 
    "CAROUSEL", 
    "CONTEXT_MENU", 
    "NOTIFICATION", 
    "PROPERTIES_SHEET", 
    "REWARD_WINDOW", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.constants.CustomizationModes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "BASE", 
    "BASE_STYLES", 
    "CUSTOM", 
    "STYLES", 
    "STYLE_2D", 
    "STYLE_2D_EDITABLE", 
    "STYLE_3D"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.constants.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.customization.constants.CustomizationModeSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.constants.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)