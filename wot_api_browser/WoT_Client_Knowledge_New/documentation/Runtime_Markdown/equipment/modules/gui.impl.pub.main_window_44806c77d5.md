# gui.impl.pub.main_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.pub.main_window
- **Objects:** 16
- **Updated:** 2026-12-02 11:14:15

## Objects

### gui.impl.pub.main_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/main_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MainWindow", 
    "R", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.pub.main_window.MainWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.pub.main_window.MainWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_window.MainWindow"
}

**Additional Topics:** User Interface

### gui.impl.pub.main_window.MainWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_window.MainWindow"
}

**Additional Topics:** User Interface

### gui.impl.pub.main_window.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Resources and Configuration

### gui.impl.pub.main_window.WindowFlags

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

**Additional Topics:** User Interface

### gui.impl.pub.main_window.WindowImpl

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

**Additional Topics:** User Interface

### gui.impl.pub.main_window.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_window.WindowImpl"
}

**Additional Topics:** User Interface

### gui.impl.pub.main_window.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_window.WindowImpl"
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.impl.pub.main_window.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_window.WindowImpl"
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.impl.pub.main_window.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_window.WindowImpl"
}

**Additional Topics:** User Interface

### gui.impl.pub.main_window.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.main_window.WindowImpl"
}

**Additional Topics:** User Interface

### gui.impl.pub.main_window.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_window.WindowImpl"
}

**Additional Topics:** User Interface

### gui.impl.pub.main_window.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_window.WindowImpl"
}

**Additional Topics:** User Interface

### gui.impl.pub.main_window.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_window.WindowImpl"
}

**Additional Topics:** User Interface

### gui.impl.pub.main_window.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.main_window.WindowImpl"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

## Relationships

- gui.impl.pub.main_window.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.main_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.main_window.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.pub.main_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.main_window.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.pub.main_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.main_window.WindowImpl.center (Runtime class dictionary)
- gui.impl.pub.main_window.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.pub.main_window.WindowImpl.area (Runtime property descriptor)
- gui.impl.pub.main_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.main_window.WindowImpl.move (Runtime class dictionary)
- gui.impl.pub.main_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.main_window.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.pub.main_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.main_window.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.main_window.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.pub.main_window.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.pub.main_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.main_window.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub.main_window.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.main_window - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.pub.main_window.MainWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.main_window.MainWindow - **DECLARES_METHOD** -> gui.impl.pub.main_window.MainWindow._finalize (Runtime class dictionary)
- gui.impl.pub.main_window.MainWindow - **DECLARES_METHOD** -> gui.impl.pub.main_window.MainWindow._initialize (Runtime class dictionary)