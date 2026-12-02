# comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers
- **Objects:** 8
- **Updated:** 2026-12-02 10:58:16

## Objects

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_i18n_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DIVISION_MAP", 
    "Division", 
    "R", 
    "RANK_MAP", 
    "Rank", 
    "absolute_import", 
    "backport", 
    "getDivisionLocale", 
    "getRankLocale"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Division

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "A", 
    "B", 
    "C", 
    "D", 
    "E", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Division._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Division"
}

**Additional Topics:** User Interface, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Rank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Rank._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Rank"
}

**Additional Topics:** User Interface, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.getDivisionLocale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (division)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.getRankLocale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rank)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Division - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Division - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Division._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Rank - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Rank - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers.Rank._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)