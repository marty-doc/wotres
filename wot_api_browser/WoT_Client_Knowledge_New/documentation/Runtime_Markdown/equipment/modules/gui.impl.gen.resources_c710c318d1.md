# gui.impl.gen.resources

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.gen.resources
- **Objects:** 15
- **Updated:** 2026-12-02 11:06:17

## Objects

### gui.impl.gen.resources

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/resources/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "GuiApplication", 
    "R"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.impl.gen.resources.GuiApplication

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_GuiApplication__instance", 
    "_setServerTimeCallback", 
    "destroy", 
    "formatters", 
    "getInstance", 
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

**Additional Topics:** Resources and Configuration, User Interface

### gui.impl.gen.resources.GuiApplication._setServerTimeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Events and Handlers, User Interface

### gui.impl.gen.resources.GuiApplication.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

**Additional Topics:** Resources and Configuration, Damage and Destruction, User Interface

### gui.impl.gen.resources.GuiApplication.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.impl.gen.resources.GuiApplication.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.impl.gen.resources.GuiApplication.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.impl.gen.resources.GuiApplication.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.impl.gen.resources.GuiApplication.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.impl.gen.resources.GuiApplication.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.impl.gen.resources.GuiApplication.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Platform and System Integration

### gui.impl.gen.resources.GuiApplication.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.impl.gen.resources.GuiApplication.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

**Additional Topics:** Resources and Configuration, User Interface, Logging and Diagnostics

### gui.impl.gen.resources.GuiApplication.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

**Additional Topics:** User Interface, Resources and Configuration, Platform and System Integration

### gui.impl.gen.resources.R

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

## Relationships

- gui.impl.gen.resources.GuiApplication - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.resources.GuiApplication - **DECLARES_METHOD** -> gui.impl.gen.resources.GuiApplication._setServerTimeCallback (Runtime class dictionary)
- gui.impl.gen.resources.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gen.resources.GuiApplication.scale (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication - **DECLARES_METHOD** -> gui.impl.gen.resources.GuiApplication.getInstance (Runtime class dictionary)
- gui.impl.gen.resources.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gen.resources.GuiApplication.resourceManager (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gen.resources.GuiApplication.uiLogger (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gen.resources.GuiApplication.formatters (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication - **DECLARES_METHOD** -> gui.impl.gen.resources.GuiApplication.init (Runtime class dictionary)
- gui.impl.gen.resources.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gen.resources.GuiApplication.tutorial (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication - **DECLARES_METHOD** -> gui.impl.gen.resources.GuiApplication.destroy (Runtime class dictionary)
- gui.impl.gen.resources.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gen.resources.GuiApplication.layoutManager (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gen.resources.GuiApplication.windowsManager (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gen.resources.GuiApplication.systemLocale (Runtime property descriptor)