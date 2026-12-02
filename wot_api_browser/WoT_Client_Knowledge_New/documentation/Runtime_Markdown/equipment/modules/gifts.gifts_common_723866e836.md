# gifts.gifts_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gifts.gifts_common
- **Objects:** 15
- **Updated:** 2026-12-02 11:00:05

## Objects

### gifts.gifts_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/gifts/gifts_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ClientReqStrategy", 
    "Gift", 
    "GiftEventID", 
    "GiftEventState", 
    "GiftStatus", 
    "IS_DEVELOPMENT", 
    "SoftException", 
    "UNKNOWN_SENDER_ID", 
    "UNPROCESSED_GIFT_DB_ID", 
    "absolute_import"
  ]
}

### gifts.gifts_common.ClientReqStrategy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "AUTO", 
    "DEMAND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication

### gifts.gifts_common.Gift

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_giftID", 
    "_giftItemID", 
    "_meta", 
    "_senderID", 
    "_status", 
    "giftID", 
    "giftItemID", 
    "status", 
    "toOpenExtra"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gifts.gifts_common.Gift.giftID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gifts.gifts_common.Gift"
}

### gifts.gifts_common.Gift.giftItemID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gifts.gifts_common.Gift"
}

### gifts.gifts_common.Gift.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gifts.gifts_common.Gift"
}

### gifts.gifts_common.Gift.toOpenExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gifts.gifts_common.Gift"
}

### gifts.gifts_common.GiftEventID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "DEV_TEST", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### gifts.gifts_common.GiftEventState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DISABLED", 
    "ENABLED", 
    "SUSPENDED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### gifts.gifts_common.GiftStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "AVAILABLE", 
    "NEW", 
    "OPENED", 
    "TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gifts.gifts_common.GiftStatus.TYPE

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
  "owner_class": "gifts.gifts_common.GiftStatus"
}

**Additional Topics:** Localization and Text

### gifts.gifts_common.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gifts.gifts_common.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### gifts.gifts_common.UNKNOWN_SENDER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gifts.gifts_common.UNPROCESSED_GIFT_DB_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Platform and System Integration

## Relationships

- gifts.gifts_common.GiftStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gifts.gifts_common.GiftStatus - **DECLARES_METHOD** -> gifts.gifts_common.GiftStatus.TYPE (Runtime class dictionary)
- gifts.gifts_common.GiftEventState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gifts.gifts_common.Gift - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gifts.gifts_common.Gift - **DECLARES_PROPERTY** -> gifts.gifts_common.Gift.status (Runtime property descriptor)
- gifts.gifts_common.Gift - **DECLARES_PROPERTY** -> gifts.gifts_common.Gift.giftID (Runtime property descriptor)
- gifts.gifts_common.Gift - **DECLARES_METHOD** -> gifts.gifts_common.Gift.toOpenExtra (Runtime class dictionary)
- gifts.gifts_common.Gift - **DECLARES_PROPERTY** -> gifts.gifts_common.Gift.giftItemID (Runtime property descriptor)
- gifts.gifts_common.ClientReqStrategy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gifts.gifts_common.GiftEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gifts.gifts_common.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)