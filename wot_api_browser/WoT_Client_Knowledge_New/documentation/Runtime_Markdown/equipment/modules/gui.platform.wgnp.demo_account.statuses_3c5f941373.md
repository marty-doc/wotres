# gui.platform.wgnp.demo_account.statuses

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.platform.wgnp.demo_account.statuses
- **Objects:** 27
- **Updated:** 2026-12-02 11:15:02

## Objects

### gui.platform.wgnp.demo_account.statuses

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/wgnp/demo_account/statuses.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "Codes", 
    "DemoAccCredentialsStatus", 
    "DemoAccNicknameStatus", 
    "EMAIL_CONFIRMATION_TOKEN_NAME", 
    "IItemsCache", 
    "Status", 
    "StatusTypes", 
    "createCredentialStatusFromResponse", 
    "createCredentialsConfirmationStatus", 
    "createNicknameStatusFromResponse", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.Codes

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.Codes._member_type_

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
  "owner_class": "gui.platform.wgnp.demo_account.statuses.Codes"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isSpaWeakPassword", 
    "login"
  ], 
  "bases": [
    "gui.platform.base.statuses.status.Status"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus.isSpaWeakPassword

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus.login

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.DemoAccNicknameStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "cost"
  ], 
  "bases": [
    "gui.platform.base.statuses.status.Status"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.DemoAccNicknameStatus.cost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.DemoAccNicknameStatus"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.EMAIL_CONFIRMATION_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

acc_completion:email_confirm

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.platform.wgnp.demo_account.statuses.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.Status

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_data", 
    "_type", 
    "data", 
    "isUndefined", 
    "type", 
    "typeIs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.Status.data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.Status"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.Status.isUndefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.Status"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.Status.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.statuses.Status"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.Status.typeIs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.statuses.Status"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.StatusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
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

### gui.platform.wgnp.demo_account.statuses.StatusTypes._member_type_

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
  "owner_class": "gui.platform.wgnp.demo_account.statuses.StatusTypes"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.createCredentialStatusFromResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (response)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.createCredentialsConfirmationStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.statuses.createNicknameStatusFromResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (response)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

## Relationships

- gui.platform.wgnp.demo_account.statuses.Status - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.demo_account.statuses.Status - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.statuses.Status.data (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.Status - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.statuses.Status.typeIs (Runtime class dictionary)
- gui.platform.wgnp.demo_account.statuses.Status - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.statuses.Status.type (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.Status - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.statuses.Status.isUndefined (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.Codes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.platform.wgnp.demo_account.statuses.Codes - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.statuses.Codes._member_type_ (Runtime class dictionary)
- gui.platform.wgnp.demo_account.statuses.DemoAccNicknameStatus - **INHERITS** -> gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.demo_account.statuses.DemoAccNicknameStatus - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.statuses.DemoAccNicknameStatus.cost (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus - **INHERITS** -> gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus.isSpaWeakPassword (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.statuses.DemoAccCredentialsStatus.login (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.platform.wgnp.demo_account.statuses.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.platform.wgnp.demo_account.statuses.IItemsCache - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.statuses.IItemsCache.waitForSync (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.IItemsCache - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.statuses.IItemsCache.items (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.IItemsCache - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.statuses.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.platform.wgnp.demo_account.statuses.IItemsCache - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.statuses.IItemsCache.update (Runtime class dictionary)
- gui.platform.wgnp.demo_account.statuses.IItemsCache - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.statuses.IItemsCache.fini (Runtime class dictionary)
- gui.platform.wgnp.demo_account.statuses.IItemsCache - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.statuses.IItemsCache.init (Runtime class dictionary)
- gui.platform.wgnp.demo_account.statuses.IItemsCache - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.statuses.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.platform.wgnp.demo_account.statuses - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.wgnp.demo_account.statuses.StatusTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.platform.wgnp.demo_account.statuses.StatusTypes - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.statuses.StatusTypes._member_type_ (Runtime class dictionary)