# gui.Scaleform.daapi.view.lobby.customization.popovers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.popovers
- **Objects:** 11
- **Updated:** 2026-12-02 11:01:13

## Objects

### gui.Scaleform.daapi.view.lobby.customization.popovers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "C11nPopoverItemData", 
    "ItemsGroupVO", 
    "TYPES_ORDER", 
    "absolute_import", 
    "custom_popover", 
    "editable_style_popover", 
    "namedtuple", 
    "orderKey", 
    "progressive_style_popover", 
    "style_popover"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.C11nPopoverItemData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "isBase", 
    "isFromInventory", 
    "isRemovable", 
    "isRemoved", 
    "item", 
    "season", 
    "slotsIds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ItemsGroupVO(userName, titleLabel, isTitle)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isTitle", 
    "titleLabel", 
    "userName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ItemsGroupVO object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ItemsGroupVO object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO.isTitle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO.titleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO.userName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.orderKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO.titleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO.isTitle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.C11nPopoverItemData - **INHERITS** -> __builtin__.object (Runtime class __bases__)