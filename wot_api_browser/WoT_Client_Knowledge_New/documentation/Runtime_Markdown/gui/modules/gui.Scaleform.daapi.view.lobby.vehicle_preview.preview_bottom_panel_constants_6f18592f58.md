# gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants
- **Objects:** 20
- **Updated:** 2026-12-02 11:02:33

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/preview_bottom_panel_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Enum", 
    "ITEM_PACK_OBTAINING_METHOD_INFO", 
    "ObtainingMethodInfo", 
    "ObtainingMethods", 
    "R", 
    "SHOWCASE_STYLE_OBTAINING_METHOD_INFO", 
    "_Enum", 
    "_logger", 
    "absolute_import", 
    "getItemPackObtainingInfo", 
    "getShowcaseStyleObtainingInfo", 
    "logging", 
    "namedtuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ObtainingMethodInfo(confirmation_key, btn_label)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "btn_label", 
    "confirmation_key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ObtainingMethodInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ObtainingMethodInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo.btn_label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo.confirmation_key

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethods

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BUY", 
    "OBTAIN_FOR_COINS", 
    "OBTAIN_FOR_FREE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethods._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethods"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.R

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "hasValue"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.getItemPackObtainingInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obtainingMethod=buy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.getShowcaseStyleObtainingInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obtainingMethod=buy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo.btn_label (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo.confirmation_key (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum._convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethods - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethods - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethods._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum.hasValue (Runtime class dictionary)