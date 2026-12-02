# gui.impl.backport

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.backport
- **Objects:** 37
- **Updated:** 2026-12-02 11:06:03

## Objects

### gui.impl.backport

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/backport/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BackportContextMenuWindow", 
    "BackportTooltipWindow", 
    "TooltipData", 
    "absolute_import", 
    "backport_context_menu", 
    "backport_pop_over", 
    "backport_r", 
    "backport_system_locale", 
    "backport_time_utils", 
    "backport_tooltip", 
    "createContextMenuData", 
    "createTooltipData", 
    "getDateTimeFormat", 
    "getFractionalFormat", 
    "getGoldFormat", 
    "getIntegralFormat", 
    "getLongDateFormat", 
    "getLongTimeFormat", 
    "getNiceNumberFormat", 
    "getShortDateFormat", 
    "getShortDateTimeFormat", 
    "getShortTimeFormat", 
    "getTillTimeStringByRClass", 
    "getYearMonthFormat", 
    "image", 
    "layout", 
    "lower", 
    "msgid", 
    "ntext", 
    "sound", 
    "text", 
    "upper"
  ]
}

**Additional Topics:** User Interface

### gui.impl.backport.BackportContextMenuWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.backport.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.BackportContextMenuWindow"
}

**Additional Topics:** User Interface, Events and Handlers, Localization and Text

### gui.impl.backport.BackportContextMenuWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.BackportContextMenuWindow"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.backport.BackportContextMenuWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.BackportContextMenuWindow"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.backport.BackportTooltipWindow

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

**Additional Topics:** User Interface

### gui.impl.backport.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.impl.backport.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.backport.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.backport.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.backport.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.backport.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.backport.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.backport.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.backport.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.backport.createContextMenuData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.backport.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.getDateTimeFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.getFractionalFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.getGoldFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.getIntegralFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.getLongDateFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.getLongTimeFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.getNiceNumberFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.getShortDateFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.getShortDateTimeFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.getShortTimeFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.getTillTimeStringByRClass

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.getYearMonthFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.image

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.layout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.lower

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.msgid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.ntext

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId, n, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.backport.sound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface

### gui.impl.backport.text

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.backport.upper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.backport.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.backport - **IMPORTS** -> gui.impl.backport.backport_system_locale (Runtime module namespace reference)
- gui.impl.backport - **IMPORTS** -> gui.impl.backport.backport_r (Runtime module namespace reference)
- gui.impl.backport - **IMPORTS** -> gui.impl.backport.backport_context_menu (Runtime module namespace reference)
- gui.impl.backport.BackportContextMenuWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.backport.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.backport.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.backport.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.backport.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.backport.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.backport.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.backport - **IMPORTS** -> gui.impl.backport.backport_pop_over (Runtime module namespace reference)
- gui.impl.backport.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.backport.TooltipData - **DECLARES_METHOD** -> gui.impl.backport.TooltipData._make (Runtime class dictionary)
- gui.impl.backport.TooltipData - **DECLARES_PROPERTY** -> gui.impl.backport.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.backport.TooltipData - **DECLARES_METHOD** -> gui.impl.backport.TooltipData._asdict (Runtime class dictionary)
- gui.impl.backport.TooltipData - **DECLARES_PROPERTY** -> gui.impl.backport.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.backport.TooltipData - **DECLARES_METHOD** -> gui.impl.backport.TooltipData._replace (Runtime class dictionary)
- gui.impl.backport.TooltipData - **DECLARES_PROPERTY** -> gui.impl.backport.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.backport.TooltipData - **DECLARES_PROPERTY** -> gui.impl.backport.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.backport.TooltipData - **DECLARES_PROPERTY** -> gui.impl.backport.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.backport - **IMPORTS** -> gui.impl.backport.backport_tooltip (Runtime module namespace reference)
- gui.impl.backport - **IMPORTS** -> gui.impl.backport.backport_time_utils (Runtime module namespace reference)