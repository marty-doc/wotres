# telecom_rentals_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/telecom_rentals_common
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:05

## Objects

### telecom_rentals_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/telecom_rentals_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IntEnum", 
    "PARTNERSHIP_BLOCKED_TOKEN_NAME", 
    "PARTNERSHIP_TOKEN_NAME", 
    "PartnershipState", 
    "RENT_TOKEN_NAME", 
    "ROSTER_EXPIRATION_TOKEN_NAME", 
    "TELECOM_RENTALS_CONFIG", 
    "TELECOM_RENTALS_RENT_KEY", 
    "absolute_import"
  ]
}

### telecom_rentals_common.IntEnum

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

### telecom_rentals_common.IntEnum._member_type_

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
  "owner_class": "telecom_rentals_common.IntEnum"
}

**Additional Topics:** Localization and Text

### telecom_rentals_common.PARTNERSHIP_BLOCKED_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom_partnership_blocked_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### telecom_rentals_common.PARTNERSHIP_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom_partnership_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### telecom_rentals_common.PartnershipState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE_PARTNERSHIP", 
    "BLOCKED_PARTNERSHIP", 
    "NO_PARTNERSHIP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### telecom_rentals_common.PartnershipState._member_type_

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
  "owner_class": "telecom_rentals_common.PartnershipState"
}

**Additional Topics:** Localization and Text

### telecom_rentals_common.RENT_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom_rent_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### telecom_rentals_common.ROSTER_EXPIRATION_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom_roster_expiration_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Matchmaker and Matchmaking

### telecom_rentals_common.TELECOM_RENTALS_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom_rentals_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### telecom_rentals_common.TELECOM_RENTALS_RENT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

## Relationships

- telecom_rentals_common.PartnershipState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- telecom_rentals_common.PartnershipState - **DECLARES_METHOD** -> telecom_rentals_common.PartnershipState._member_type_ (Runtime class dictionary)
- telecom_rentals_common.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- telecom_rentals_common.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- telecom_rentals_common.IntEnum - **DECLARES_METHOD** -> telecom_rentals_common.IntEnum._member_type_ (Runtime class dictionary)