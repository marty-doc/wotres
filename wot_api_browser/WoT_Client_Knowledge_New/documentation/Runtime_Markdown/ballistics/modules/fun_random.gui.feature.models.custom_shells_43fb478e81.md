# fun_random.gui.feature.models.custom_shells

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/fun_random.gui.feature.models.custom_shells
- **Objects:** 12
- **Updated:** 2026-12-02 10:59:24

## Objects

### fun_random.gui.feature.models.custom_shells

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/models/custom_shells.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "FunCustomShell", 
    "FunCustomShellSlot", 
    "absolute_import", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_shells.FunCustomShell

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "fromCustomShellConfig", 
    "fromShellItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_shells.FunCustomShell.fromCustomShellConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shellConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShell"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.models.custom_shells.FunCustomShell.fromShellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShell"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "command", 
    "fromCustomLayoutConfig", 
    "fromShellItem", 
    "imageNameOverride", 
    "originalIndex", 
    "shell", 
    "tooltipOverride"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.command

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.fromCustomLayoutConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, customShellsConfig, layoutConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.fromShellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, customShellsConfig, layoutConfig, shell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.imageNameOverride

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.originalIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.shell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.tooltipOverride

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.feature.models.custom_shells.FunCustomShell - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.custom_shells.FunCustomShell - **DECLARES_METHOD** -> fun_random.gui.feature.models.custom_shells.FunCustomShell.fromCustomShellConfig (Runtime class dictionary)
- fun_random.gui.feature.models.custom_shells.FunCustomShell - **DECLARES_METHOD** -> fun_random.gui.feature.models.custom_shells.FunCustomShell.fromShellItem (Runtime class dictionary)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot - **DECLARES_PROPERTY** -> fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.shell (Runtime property descriptor)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot - **DECLARES_METHOD** -> fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.fromCustomLayoutConfig (Runtime class dictionary)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot - **DECLARES_PROPERTY** -> fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.imageNameOverride (Runtime property descriptor)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot - **DECLARES_PROPERTY** -> fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.tooltipOverride (Runtime property descriptor)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot - **DECLARES_PROPERTY** -> fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.command (Runtime property descriptor)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot - **DECLARES_METHOD** -> fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.fromShellItem (Runtime class dictionary)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot - **DECLARES_PROPERTY** -> fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.originalIndex (Runtime property descriptor)
- fun_random.gui.feature.models.custom_shells - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.models.custom_shells - **IMPORTS** -> items.vehicles (Runtime module namespace reference)