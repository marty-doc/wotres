# frameworks.wulf.gui_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.gui_constants
- **Objects:** 27
- **Updated:** 2026-12-02 10:58:58

## Objects

### frameworks.wulf.gui_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/gui_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CaseType", 
    "ChildFlags", 
    "DateFormatType", 
    "Enum", 
    "NumberFormatType", 
    "PositionAnchor", 
    "RealFormatType", 
    "ShowingStatus", 
    "TimeFormatType", 
    "ViewEventType", 
    "ViewFlags", 
    "ViewStatus", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowStatus", 
    "absolute_import"
  ]
}

### frameworks.wulf.gui_constants.CONST_CONTAINER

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

### frameworks.wulf.gui_constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_constants.CONST_CONTAINER"
}

### frameworks.wulf.gui_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_constants.CONST_CONTAINER"
}

### frameworks.wulf.gui_constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_constants.CONST_CONTAINER"
}

### frameworks.wulf.gui_constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_constants.CONST_CONTAINER"
}

### frameworks.wulf.gui_constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_constants.CONST_CONTAINER"
}

### frameworks.wulf.gui_constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_constants.CONST_CONTAINER"
}

### frameworks.wulf.gui_constants.CaseType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LOWERCASE", 
    "UPPERCASE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.ChildFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "AUTO_DESTROY", 
    "EMPTY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.DateFormatType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LONG_FORMAT", 
    "SHORT_FORMAT", 
    "YEAR_MONTH"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.gui_constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_constants.Enum"
}

### frameworks.wulf.gui_constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_constants.Enum"
}

### frameworks.wulf.gui_constants.NumberFormatType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GOLD", 
    "INTEGRAL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.PositionAnchor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BOTTOM", 
    "LEFT", 
    "RIGHT", 
    "TOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.RealFormatType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FRACTIONAL", 
    "WO_ZERO_DIGITS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.ShowingStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "HIDDEN", 
    "HIDING", 
    "SHOWING", 
    "SHOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frameworks.wulf.gui_constants.ShowingStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_constants.ShowingStatus"
}

### frameworks.wulf.gui_constants.TimeFormatType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LONG_FORMAT", 
    "SHORT_FORMAT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.ViewEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CONTEXT_MENU", 
    "DROP_DOWN", 
    "POP_OVER", 
    "TOOLTIP", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.gui_constants.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.gui_constants.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_constants.ViewFlags"
}

**Additional Topics:** User Interface

### frameworks.wulf.gui_constants.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.gui_constants.WindowFlags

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

### frameworks.wulf.gui_constants.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.gui_constants.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- frameworks.wulf.gui_constants.PositionAnchor - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.ViewFlags - **DECLARES_METHOD** -> frameworks.wulf.gui_constants.ViewFlags.getViewType (Runtime class dictionary)
- frameworks.wulf.gui_constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.gui_constants.Enum - **DECLARES_METHOD** -> frameworks.wulf.gui_constants.Enum._member_type_ (Runtime class dictionary)
- frameworks.wulf.gui_constants.Enum - **DECLARES_METHOD** -> frameworks.wulf.gui_constants.Enum._convert (Runtime class dictionary)
- frameworks.wulf.gui_constants.CaseType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.gui_constants.CONST_CONTAINER - **DECLARES_METHOD** -> frameworks.wulf.gui_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- frameworks.wulf.gui_constants.CONST_CONTAINER - **DECLARES_METHOD** -> frameworks.wulf.gui_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- frameworks.wulf.gui_constants.CONST_CONTAINER - **DECLARES_METHOD** -> frameworks.wulf.gui_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- frameworks.wulf.gui_constants.CONST_CONTAINER - **DECLARES_METHOD** -> frameworks.wulf.gui_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- frameworks.wulf.gui_constants.CONST_CONTAINER - **DECLARES_METHOD** -> frameworks.wulf.gui_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- frameworks.wulf.gui_constants.CONST_CONTAINER - **DECLARES_METHOD** -> frameworks.wulf.gui_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- frameworks.wulf.gui_constants.ShowingStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- frameworks.wulf.gui_constants.ShowingStatus - **DECLARES_METHOD** -> frameworks.wulf.gui_constants.ShowingStatus._member_type_ (Runtime class dictionary)
- frameworks.wulf.gui_constants.ChildFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.TimeFormatType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.ViewEventType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.RealFormatType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.NumberFormatType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.DateFormatType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)