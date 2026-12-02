# commendations_common.CommendationHelpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/commendations_common.CommendationHelpers
- **Objects:** 32
- **Updated:** 2026-12-02 10:57:59

## Objects

### commendations_common.CommendationHelpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/commendations_common/CommendationHelpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ARENA_COMPONENT_NAME", 
    "ARENA_CONTROLLER_NAME", 
    "ARENA_PERIOD", 
    "AVATAR_COMPONENT_NAME", 
    "BigWorld", 
    "CommendationStateType", 
    "CommendationStatistics", 
    "CommendationsSource", 
    "CommendationsState", 
    "IS_CLIENT", 
    "TEAM_INFO_LIVETAGS_COMPONENT", 
    "absolute_import", 
    "canCommendNow", 
    "getArenaComponent", 
    "getArenaController", 
    "getAvatarComponent", 
    "getCommendationState", 
    "getTeamInfoLiveTagsComponent", 
    "namedtuple", 
    "typing"
  ]
}

### commendations_common.CommendationHelpers.ARENA_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ArenaCommendationsMasterComponent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### commendations_common.CommendationHelpers.ARENA_CONTROLLER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

commendationsController

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Entities and Components

### commendations_common.CommendationHelpers.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### commendations_common.CommendationHelpers.AVATAR_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

commendations

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### commendations_common.CommendationHelpers.CommendationStateType

- Type: class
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
  "attribute_count": 56, 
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

**Additional Topics:** Localization and Text

### commendations_common.CommendationHelpers.CommendationStateType.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int.bit_length() -> int

Number of bits necessary to represent self in binary.
>>> bin(37)
'0b100101'
>>> (37).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "commendations_common.CommendationHelpers.CommendationStateType"
}

### commendations_common.CommendationHelpers.CommendationStateType.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any int.

**Attributes and Metadata (JSON):**

{
  "owner_class": "commendations_common.CommendationHelpers.CommendationStateType"
}

### commendations_common.CommendationHelpers.CommendationStatistics

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CommendationStatistics(received, sent)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "received", 
    "sent"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Statistics and Analytics

### commendations_common.CommendationHelpers.CommendationStatistics._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "commendations_common.CommendationHelpers.CommendationStatistics"
}

**Additional Topics:** Statistics and Analytics

### commendations_common.CommendationHelpers.CommendationStatistics._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommendationStatistics object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "commendations_common.CommendationHelpers.CommendationStatistics"
}

**Additional Topics:** Statistics and Analytics

### commendations_common.CommendationHelpers.CommendationStatistics._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommendationStatistics object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "commendations_common.CommendationHelpers.CommendationStatistics"
}

**Additional Topics:** Statistics and Analytics

### commendations_common.CommendationHelpers.CommendationStatistics.received

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "commendations_common.CommendationHelpers.CommendationStatistics"
}

**Additional Topics:** Statistics and Analytics

### commendations_common.CommendationHelpers.CommendationStatistics.sent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "commendations_common.CommendationHelpers.CommendationStatistics"
}

**Additional Topics:** Statistics and Analytics

### commendations_common.CommendationHelpers.CommendationsSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CALLOUT", 
    "EARS", 
    "TAB_SCREEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### commendations_common.CommendationHelpers.CommendationsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "MUTUAL", 
    "RECEIVED", 
    "SENT", 
    "UNSENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_transitionStateOnReceive", 
    "_transitionStateOnSend", 
    "_value2member_map_", 
    "canSend", 
    "isReceived", 
    "isSent", 
    "transition"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### commendations_common.CommendationHelpers.CommendationsState._member_type_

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
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState"
}

**Additional Topics:** Localization and Text

### commendations_common.CommendationHelpers.CommendationsState._transitionStateOnReceive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState"
}

### commendations_common.CommendationHelpers.CommendationsState._transitionStateOnSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState"
}

### commendations_common.CommendationHelpers.CommendationsState.canSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState"
}

### commendations_common.CommendationHelpers.CommendationsState.isReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState"
}

### commendations_common.CommendationHelpers.CommendationsState.isSent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState"
}

### commendations_common.CommendationHelpers.CommendationsState.transition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSender)

**Attributes and Metadata (JSON):**

{
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState"
}

### commendations_common.CommendationHelpers.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### commendations_common.CommendationHelpers.TEAM_INFO_LIVETAGS_COMPONENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

liveTagsInfoComponent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### commendations_common.CommendationHelpers.canCommendNow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (period)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### commendations_common.CommendationHelpers.getArenaComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### commendations_common.CommendationHelpers.getArenaController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components

### commendations_common.CommendationHelpers.getAvatarComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### commendations_common.CommendationHelpers.getCommendationState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### commendations_common.CommendationHelpers.getTeamInfoLiveTagsComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### commendations_common.CommendationHelpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- commendations_common.CommendationHelpers.CommendationStatistics - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- commendations_common.CommendationHelpers.CommendationStatistics - **DECLARES_PROPERTY** -> commendations_common.CommendationHelpers.CommendationStatistics.received (Runtime property descriptor)
- commendations_common.CommendationHelpers.CommendationStatistics - **DECLARES_METHOD** -> commendations_common.CommendationHelpers.CommendationStatistics._make (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationStatistics - **DECLARES_METHOD** -> commendations_common.CommendationHelpers.CommendationStatistics._replace (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationStatistics - **DECLARES_METHOD** -> commendations_common.CommendationHelpers.CommendationStatistics._asdict (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationStatistics - **DECLARES_PROPERTY** -> commendations_common.CommendationHelpers.CommendationStatistics.sent (Runtime property descriptor)
- commendations_common.CommendationHelpers.CommendationsState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- commendations_common.CommendationHelpers.CommendationsState - **DECLARES_METHOD** -> commendations_common.CommendationHelpers.CommendationsState._member_type_ (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationsState - **DECLARES_METHOD** -> commendations_common.CommendationHelpers.CommendationsState.canSend (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationsState - **DECLARES_PROPERTY** -> commendations_common.CommendationHelpers.CommendationsState.isReceived (Runtime property descriptor)
- commendations_common.CommendationHelpers.CommendationsState - **DECLARES_PROPERTY** -> commendations_common.CommendationHelpers.CommendationsState.isSent (Runtime property descriptor)
- commendations_common.CommendationHelpers.CommendationsState - **DECLARES_METHOD** -> commendations_common.CommendationHelpers.CommendationsState._transitionStateOnSend (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationsState - **DECLARES_METHOD** -> commendations_common.CommendationHelpers.CommendationsState.transition (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationsState - **DECLARES_METHOD** -> commendations_common.CommendationHelpers.CommendationsState._transitionStateOnReceive (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationStateType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- commendations_common.CommendationHelpers.CommendationStateType - **DECLARES_METHOD** -> commendations_common.CommendationHelpers.CommendationStateType.conjugate (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationStateType - **DECLARES_METHOD** -> commendations_common.CommendationHelpers.CommendationStateType.bit_length (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationsSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- commendations_common.CommendationHelpers - **IMPORTS** -> typing (Runtime module namespace reference)
- commendations_common.CommendationHelpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)