# gui.impl.lobby.crew.container_vews.personal_file

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.personal_file
- **Objects:** 16
- **Updated:** 2026-12-02 11:11:17

## Objects

### gui.impl.lobby.crew.container_vews.personal_file

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/personal_file/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IGuiLoader", 
    "R", 
    "components", 
    "context", 
    "controller", 
    "events", 
    "getPersonalFileView", 
    "personal_file_view", 
    "replace_none_kwargs", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.crew.container_vews.personal_file.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.container_vews.personal_file.getPersonalFileView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.crew.container_vews.personal_file - **IMPORTS** -> gui.impl.lobby.crew.container_vews.personal_file.context (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file - **IMPORTS** -> gui.impl.lobby.crew.container_vews.personal_file.events (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file - **IMPORTS** -> gui.impl.lobby.crew.container_vews.personal_file.controller (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file - **IMPORTS** -> gui.impl.lobby.crew.container_vews.personal_file.components (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file - **IMPORTS** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view (Runtime module namespace reference)