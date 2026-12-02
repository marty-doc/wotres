# gui.gift_system.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.constants
- **Objects:** 14
- **Updated:** 2026-12-02 11:05:47

## Objects

### gui.gift_system.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEV_STAMP_CODE", 
    "Enum", 
    "GiftMessageType", 
    "GifterResponseState", 
    "HubUpdateReason", 
    "IntEnum", 
    "unique"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.constants.DEV_STAMP_CODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

giftSystem_1_devStamp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.constants.Enum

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.constants.Enum"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.constants.Enum"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.constants.GiftMessageType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "HISTORY", 
    "INCOME", 
    "LIMITS", 
    "OUTCOME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.constants.GiftMessageType._member_type_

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
  "owner_class": "gui.gift_system.constants.GiftMessageType"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.gift_system.constants.GifterResponseState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CENTER_DISCONNECTED", 
    "REQUESTS_DISABLED", 
    "REQUEST_IN_PROGRESS", 
    "WEB_FAILURE", 
    "WEB_SUCCESS", 
    "WGCG_NOT_AVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.constants.GifterResponseState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.constants.GifterResponseState"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.constants.HubUpdateReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "HISTORY", 
    "INCOME_GIFT", 
    "KEEPER_CLEAR", 
    "OUTCOME_GIFT", 
    "SETTINGS", 
    "STAMPER_UPDATE", 
    "WEB_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.constants.HubUpdateReason._member_type_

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
  "owner_class": "gui.gift_system.constants.HubUpdateReason"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.gift_system.constants.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.constants.IntEnum._member_type_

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
  "owner_class": "gui.gift_system.constants.IntEnum"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.gift_system.constants.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.gift_system.constants.GiftMessageType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.gift_system.constants.GiftMessageType - **DECLARES_METHOD** -> gui.gift_system.constants.GiftMessageType._member_type_ (Runtime class dictionary)
- gui.gift_system.constants.GifterResponseState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.gift_system.constants.GifterResponseState - **DECLARES_METHOD** -> gui.gift_system.constants.GifterResponseState._member_type_ (Runtime class dictionary)
- gui.gift_system.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.constants.Enum - **DECLARES_METHOD** -> gui.gift_system.constants.Enum._member_type_ (Runtime class dictionary)
- gui.gift_system.constants.Enum - **DECLARES_METHOD** -> gui.gift_system.constants.Enum._convert (Runtime class dictionary)
- gui.gift_system.constants.HubUpdateReason - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.gift_system.constants.HubUpdateReason - **DECLARES_METHOD** -> gui.gift_system.constants.HubUpdateReason._member_type_ (Runtime class dictionary)
- gui.gift_system.constants.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.gift_system.constants.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.gift_system.constants.IntEnum - **DECLARES_METHOD** -> gui.gift_system.constants.IntEnum._member_type_ (Runtime class dictionary)