# frameworks.wulf.view.layout_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.view.layout_manager
- **Objects:** 19
- **Updated:** 2026-12-02 10:58:59

## Objects

### frameworks.wulf.view.layout_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/view/layout_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "LayoutManager", 
    "PyObjectEntity", 
    "_logger", 
    "absolute_import", 
    "defaultdict", 
    "logging", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.view.layout_manager.LayoutManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "createAbsoluteLayout", 
    "destroy", 
    "destroyLayouts", 
    "getLayoutByName"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.view.layout_manager.LayoutManager.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.layout_manager.LayoutManager"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.layout_manager.LayoutManager.createAbsoluteLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, layoutName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.layout_manager.LayoutManager"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.layout_manager.LayoutManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.layout_manager.LayoutManager"
}

**Additional Topics:** Damage and Destruction, User Interface

### frameworks.wulf.view.layout_manager.LayoutManager.destroyLayouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.layout_manager.LayoutManager"
}

**Additional Topics:** Damage and Destruction, User Interface

### frameworks.wulf.view.layout_manager.LayoutManager.getLayoutByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, layoutName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.layout_manager.LayoutManager"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.layout_manager.PyObjectEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PyObjectEntity__cppObject", 
    "_bind", 
    "_unbind", 
    "bind", 
    "isBound", 
    "proxy", 
    "unbind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.layout_manager.PyObjectEntity._bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.layout_manager.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.layout_manager.PyObjectEntity._unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.layout_manager.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.layout_manager.PyObjectEntity.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.layout_manager.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.layout_manager.PyObjectEntity.isBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.layout_manager.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.layout_manager.PyObjectEntity.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.layout_manager.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.layout_manager.PyObjectEntity.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.layout_manager.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.layout_manager._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### frameworks.wulf.view.layout_manager.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### frameworks.wulf.view.layout_manager.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.layout_manager.defaultdict"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.layout_manager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frameworks.wulf.view.layout_manager.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- frameworks.wulf.view.layout_manager.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- frameworks.wulf.view.layout_manager.defaultdict - **DECLARES_METHOD** -> frameworks.wulf.view.layout_manager.defaultdict.copy (Runtime class dictionary)
- frameworks.wulf.view.layout_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- frameworks.wulf.view.layout_manager.PyObjectEntity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.layout_manager.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.layout_manager.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.layout_manager.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.layout_manager.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.PyObjectEntity - **DECLARES_PROPERTY** -> frameworks.wulf.view.layout_manager.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.view.layout_manager.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.layout_manager.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.layout_manager.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.view.layout_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- frameworks.wulf.view.layout_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks.wulf.view.layout_manager.LayoutManager - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.view.layout_manager.LayoutManager - **DECLARES_METHOD** -> frameworks.wulf.view.layout_manager.LayoutManager.destroy (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.LayoutManager - **DECLARES_METHOD** -> frameworks.wulf.view.layout_manager.LayoutManager.destroyLayouts (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.LayoutManager - **DECLARES_METHOD** -> frameworks.wulf.view.layout_manager.LayoutManager.create (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.LayoutManager - **DECLARES_METHOD** -> frameworks.wulf.view.layout_manager.LayoutManager.createAbsoluteLayout (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.LayoutManager - **DECLARES_METHOD** -> frameworks.wulf.view.layout_manager.LayoutManager.getLayoutByName (Runtime class dictionary)