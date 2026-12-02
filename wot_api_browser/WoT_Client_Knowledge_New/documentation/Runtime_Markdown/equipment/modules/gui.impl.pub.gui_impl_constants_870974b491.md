# gui.impl.pub.gui_impl_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.pub.gui_impl_constants
- **Objects:** 9
- **Updated:** 2026-12-02 11:14:14

## Objects

### gui.impl.pub.gui_impl_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/gui_impl_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "ContextMenuID", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### gui.impl.pub.gui_impl_constants.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.pub.gui_impl_constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.gui_impl_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.impl.pub.gui_impl_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.gui_impl_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.impl.pub.gui_impl_constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.gui_impl_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.impl.pub.gui_impl_constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.gui_impl_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.impl.pub.gui_impl_constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.gui_impl_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.impl.pub.gui_impl_constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.gui_impl_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.impl.pub.gui_impl_constants.ContextMenuID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "EXAMPLE_ID"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- gui.impl.pub.gui_impl_constants.ContextMenuID - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.gui_impl_constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.gui_impl_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.pub.gui_impl_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.pub.gui_impl_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.pub.gui_impl_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.pub.gui_impl_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.pub.gui_impl_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.pub.gui_impl_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.pub.gui_impl_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.pub.gui_impl_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.pub.gui_impl_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.pub.gui_impl_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.pub.gui_impl_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)