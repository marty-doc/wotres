# gui.impl.pub.standard_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub.standard_window
- **Objects:** 15
- **Updated:** 2026-12-02 11:14:17

## Objects

### gui.impl.pub.standard_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/standard_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "StandardWindow", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowView", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.standard_window.StandardWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.standard_window.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.standard_window.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.standard_window.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.standard_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.standard_window.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.standard_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.standard_window.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.standard_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.standard_window.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.standard_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.standard_window.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.standard_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.standard_window.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.standard_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.standard_window.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.standard_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.standard_window.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.standard_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.standard_window.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.standard_window.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.standard_window.WindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.pub.standard_window.WindowView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.standard_window.WindowView"
}

## Relationships

- gui.impl.pub.standard_window.StandardWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.standard_window.WindowView - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.standard_window.WindowView - **DECLARES_PROPERTY** -> gui.impl.pub.standard_window.WindowView.viewModel (Runtime property descriptor)
- gui.impl.pub.standard_window.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.standard_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.standard_window.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.pub.standard_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.standard_window.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.pub.standard_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.standard_window.WindowImpl.center (Runtime class dictionary)
- gui.impl.pub.standard_window.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.pub.standard_window.WindowImpl.area (Runtime property descriptor)
- gui.impl.pub.standard_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.standard_window.WindowImpl.move (Runtime class dictionary)
- gui.impl.pub.standard_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.standard_window.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.pub.standard_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.standard_window.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.standard_window.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.pub.standard_window.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.pub.standard_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.standard_window.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub.standard_window.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)