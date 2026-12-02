# gui.platform.base.response

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.platform.base.response
- **Objects:** 26
- **Updated:** 2026-12-02 11:14:53

## Objects

### gui.platform.base.response

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/base/response.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Codes", 
    "PlatformResponse", 
    "Response", 
    "enum", 
    "httplib", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.Codes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AUTHORIZATION_ERROR", 
    "HTTP_REQUEST_ERROR", 
    "POW_NOT_SOLVED", 
    "REQUEST_CANCELED", 
    "REQUEST_DESTROYED", 
    "REQUEST_TIMEOUT", 
    "SERVICE_DISABLED", 
    "SERVICE_NOT_STARTED", 
    "SUCCESS", 
    "UNEXPECTED_ERROR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.Codes._member_type_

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
  "owner_class": "gui.platform.base.response.Codes"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.response.PlatformResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_create", 
    "_isError", 
    "createAuthorizationError", 
    "createError", 
    "createHttpError", 
    "createPowNotSolved", 
    "createRequestCanceled", 
    "createRequestDestroyed", 
    "createRequestTimeout", 
    "createServiceDisabled", 
    "createServiceNotStarted", 
    "createSuccess", 
    "createUnexpectedError", 
    "getData", 
    "isCreated"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.Response"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.PlatformResponse._create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.PlatformResponse._isError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorType, *errorNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.PlatformResponse.createAuthorizationError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Security and Validation

### gui.platform.base.response.PlatformResponse.createError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.PlatformResponse.createHttpError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.PlatformResponse.createPowNotSolved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.PlatformResponse.createRequestCanceled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.response.PlatformResponse.createRequestDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.response.PlatformResponse.createRequestTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.response.PlatformResponse.createServiceDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.PlatformResponse.createServiceNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.PlatformResponse.createSuccess

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.PlatformResponse.createUnexpectedError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.PlatformResponse.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.PlatformResponse.isCreated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.response.PlatformResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.Response

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getCode", 
    "getData", 
    "getExtraCode", 
    "getHeaders", 
    "getTxtString", 
    "isSuccess"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract._Response"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.Response.getCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.Response.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.Response.getExtraCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.response.Response.getHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.Response.getTxtString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.response.Response.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.response.Response"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.platform.base.response.PlatformResponse - **INHERITS** -> gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse._create (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse.createServiceDisabled (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse.createServiceNotStarted (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_PROPERTY** -> gui.platform.base.response.PlatformResponse.isCreated (Runtime property descriptor)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse._isError (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse.createError (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse.createAuthorizationError (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse.createRequestTimeout (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse.createHttpError (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse.createSuccess (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse.createRequestCanceled (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse.createUnexpectedError (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse.createRequestDestroyed (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse.getData (Runtime class dictionary)
- gui.platform.base.response.PlatformResponse - **DECLARES_METHOD** -> gui.platform.base.response.PlatformResponse.createPowNotSolved (Runtime class dictionary)
- gui.platform.base.response - **IMPORTS** -> httplib (Runtime module namespace reference)
- gui.platform.base.response.Codes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.platform.base.response.Codes - **DECLARES_METHOD** -> gui.platform.base.response.Codes._member_type_ (Runtime class dictionary)
- gui.platform.base.response.Response - **INHERITS** -> gui.shared.utils.requesters.abstract._Response (Runtime class __bases__)
- gui.platform.base.response.Response - **DECLARES_METHOD** -> gui.platform.base.response.Response.isSuccess (Runtime class dictionary)
- gui.platform.base.response.Response - **DECLARES_METHOD** -> gui.platform.base.response.Response.getExtraCode (Runtime class dictionary)
- gui.platform.base.response.Response - **DECLARES_METHOD** -> gui.platform.base.response.Response.getTxtString (Runtime class dictionary)
- gui.platform.base.response.Response - **DECLARES_METHOD** -> gui.platform.base.response.Response.getCode (Runtime class dictionary)
- gui.platform.base.response.Response - **DECLARES_METHOD** -> gui.platform.base.response.Response.getHeaders (Runtime class dictionary)
- gui.platform.base.response.Response - **DECLARES_METHOD** -> gui.platform.base.response.Response.getData (Runtime class dictionary)
- gui.platform.base.response - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.base.response - **IMPORTS** -> enum (Runtime module namespace reference)