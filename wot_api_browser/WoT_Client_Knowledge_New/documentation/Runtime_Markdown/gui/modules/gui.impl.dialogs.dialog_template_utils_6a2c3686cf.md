# gui.impl.dialogs.dialog_template_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.dialogs.dialog_template_utils
- **Objects:** 31
- **Updated:** 2026-12-02 11:06:13

## Objects

### gui.impl.dialogs.dialog_template_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/dialog_template_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENCIES_CONSTANTS", 
    "IGuiLoader", 
    "PyResAccessor", 
    "absolute_import", 
    "backport", 
    "checkDialogTemplateIsOpened", 
    "closeDialogTemplate", 
    "constants", 
    "dependency", 
    "findDialogTemplatesByUniqueID", 
    "getCurrencyTooltipAlias", 
    "long", 
    "toString", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.CURRENCIES_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.IGuiLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

### gui.impl.dialogs.dialog_template_utils.PyResAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "dyn", 
    "exists", 
    "isValid", 
    "items", 
    "keys", 
    "length", 
    "num", 
    "values"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.dyn

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dyn(*args, **kwargs)
Overloaded function.

1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Return the child node named `attr` (str) or indexed `attr` (int),
without raising if it doesn't exist - check the result's validity
(bool(node)) before using it.

2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Return the child node named/indexed `attr`, or `default` (or the
'invalid' node if `default` is None) when no such child exists.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, XML and Game Configuration

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.exists

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.isValid

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.num

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

num(*args, **kwargs)
Overloaded function.

1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Alias for dyn(attr) - access a child whose name is a digit-prefixed
(e.g. numeric) key.

2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Alias for dyn(attr, default) - access a child whose name is a
digit-prefixed (e.g. numeric) key, with a fallback default.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.checkDialogTemplateIsOpened

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.closeDialogTemplate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.findDialogTemplatesByUniqueID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.getCurrencyTooltipAlias

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.dialogs.dialog_template_utils.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.dialogs.dialog_template_utils.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.long"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.long"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template_utils.toString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.dialogs.dialog_template_utils.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template_utils.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template_utils.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template_utils.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template_utils.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template_utils.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_utils.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_utils.IGuiLoader.init (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template_utils.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template_utils.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template_utils.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template_utils.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_utils.long - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_utils.long.conjugate (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.long - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_utils.long.bit_length (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.dialog_template_utils - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_utils.PyResAccessor.isValid (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_utils.PyResAccessor.exists (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_utils.PyResAccessor.keys (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_utils.PyResAccessor.dyn (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_utils.PyResAccessor.num (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_utils.PyResAccessor.values (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_utils.PyResAccessor.items (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_utils.PyResAccessor.length (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.dialogs.dialog_template_utils - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.impl.dialogs.dialog_template_utils.CURRENCIES_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)