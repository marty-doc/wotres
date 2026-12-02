# gui.platform.wgnp.demo_account.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.platform.wgnp.demo_account.controller
- **Objects:** 64
- **Updated:** 2026-12-02 11:15:01

## Objects

### gui.platform.wgnp.demo_account.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/wgnp/demo_account/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AddCredentialsParams", 
    "AsyncReturn", 
    "ChangeNicknameParams", 
    "ConfirmCredentialsParams", 
    "CredentialsStatusParams", 
    "DEFAULT_CONTEXT", 
    "DemoAccCredentialsStatus", 
    "DemoAccNicknameStatus", 
    "EMAIL_CONFIRMATION_TOKEN_NAME", 
    "IWGNPDemoAccRequestController", 
    "NICKNAME_CONTEXT", 
    "NicknameStatusParams", 
    "StatusTypes", 
    "StatusesMixin", 
    "ValidateNicknameParams", 
    "WGNPDemoAccRequestController", 
    "WGNPRequestController", 
    "createCredentialStatusFromResponse", 
    "createCredentialsConfirmationStatus", 
    "createNicknameStatusFromResponse", 
    "time", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.AddCredentialsParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "headers", 
    "method", 
    "postData", 
    "proofOfWorkURL", 
    "queryParams", 
    "response", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.AddCredentialsParams.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.AddCredentialsParams"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.ChangeNicknameParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "headers", 
    "method", 
    "postData", 
    "response", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.ChangeNicknameParams.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.ChangeNicknameParams"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.ConfirmCredentialsParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "headers", 
    "method", 
    "postData", 
    "response", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.ConfirmCredentialsParams.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.ConfirmCredentialsParams"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.CredentialsStatusParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "method", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.DEFAULT_CONTEXT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<default_ctx>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus.isSpaWeakPassword

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus.login

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.DemoAccNicknameStatus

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.DemoAccNicknameStatus.cost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.DemoAccNicknameStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.EMAIL_CONFIRMATION_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

acc_completion:email_confirm

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "addCredentials", 
    "changeNickname", 
    "confirmCredentials", 
    "credentialsAddedTime", 
    "getCredentialsStatus", 
    "getCurrentStatus", 
    "getNicknameStatus", 
    "statusEvents", 
    "validateNickname"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.addCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.changeNickname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.confirmCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.credentialsAddedTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.getCredentialsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.getCurrentStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.getNicknameStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.statusEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.validateNickname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.NICKNAME_CONTEXT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<nickname>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.NicknameStatusParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "method", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusTypes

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusTypes._member_type_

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
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DEFAULT_STATUS", 
    "_checkIsEnabled", 
    "_checkStatusTokens", 
    "_getStatus", 
    "_getStatusTokensSettings", 
    "_onClientUpdated", 
    "_onServerSettingsChanged", 
    "_processStatusTokens", 
    "_serverSettings", 
    "_start", 
    "_stop", 
    "_updateStatus", 
    "fini", 
    "getCurrentStatus", 
    "itemsCache", 
    "lobbyContext", 
    "statusEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin._checkIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin._checkStatusTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin._getStatusTokensSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.platform.wgnp.demo_account.controller.StatusesMixin._onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin._processStatusTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface

### gui.platform.wgnp.demo_account.controller.StatusesMixin._serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin._updateStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin.getCurrentStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.StatusesMixin.statusEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.ValidateNicknameParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addUserAgentHeader", 
    "auth", 
    "headers", 
    "method", 
    "postData", 
    "response", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Security and Validation

### gui.platform.wgnp.demo_account.controller.ValidateNicknameParams.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.ValidateNicknameParams"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_checkIsEnabled", 
    "_getStatusTokensSettings", 
    "_renameRequest", 
    "addCredentials", 
    "changeNickname", 
    "confirmCredentials", 
    "credentialsAddedTime", 
    "getCredentialsStatus", 
    "getNicknameStatus", 
    "validateNickname"
  ], 
  "bases": [
    "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
    "gui.platform.wgnp.base.controller.WGNPRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController._checkIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController._getStatusTokensSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController._renameRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.addCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.changeNickname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.confirmCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.credentialsAddedTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.getCredentialsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.getNicknameStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.validateNickname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_request", 
    "lobbyContext", 
    "settings"
  ], 
  "bases": [
    "gui.platform.base.controller.PlatformRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPRequestController._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.WGNPRequestController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.controller.WGNPRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.demo_account.controller.createCredentialStatusFromResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (response)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.createCredentialsConfirmationStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.demo_account.controller.createNicknameStatusFromResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (response)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.platform.wgnp.demo_account.controller.NicknameStatusParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **INHERITS** -> gui.platform.base.statuses.controller_mixin.StatusesMixin (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **INHERITS** -> gui.platform.wgnp.base.controller.WGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.confirmCredentials (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.addCredentials (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.credentialsAddedTime (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.changeNickname (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.validateNickname (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.getNicknameStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController._renameRequest (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController._checkIsEnabled (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.WGNPDemoAccRequestController.getCredentialsStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.wgnp.demo_account.controller.ConfirmCredentialsParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.ConfirmCredentialsParams - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.ConfirmCredentialsParams.response (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.CredentialsStatusParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.DemoAccNicknameStatus - **INHERITS** -> gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.DemoAccNicknameStatus - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.controller.DemoAccNicknameStatus.cost (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusesMixin._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusesMixin._stop (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusesMixin.fini (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.controller.StatusesMixin.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusesMixin._onClientUpdated (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusesMixin._checkIsEnabled (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusesMixin.getCurrentStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.controller.StatusesMixin._serverSettings (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusesMixin._start (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusesMixin._processStatusTokens (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusesMixin._updateStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusesMixin._onServerSettingsChanged (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusesMixin._getStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusesMixin._checkStatusTokens (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.AddCredentialsParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.AddCredentialsParams - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.AddCredentialsParams.response (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.ChangeNicknameParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.ChangeNicknameParams - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.ChangeNicknameParams.response (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPRequestController - **INHERITS** -> gui.platform.base.controller.PlatformRequestController (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.WGNPRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.WGNPRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.WGNPRequestController._request (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.WGNPRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.controller.WGNPRequestController.settings (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus - **INHERITS** -> gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus.isSpaWeakPassword (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.controller.DemoAccCredentialsStatus.login (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.confirmCredentials (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.addCredentials (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.credentialsAddedTime (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.validateNickname (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.getNicknameStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.changeNickname (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.getCredentialsStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.IWGNPDemoAccRequestController.getCurrentStatus (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller - **IMPORTS** -> time (Runtime module namespace reference)
- gui.platform.wgnp.demo_account.controller.StatusTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.StatusTypes - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.StatusTypes._member_type_ (Runtime class dictionary)
- gui.platform.wgnp.demo_account.controller - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.platform.wgnp.demo_account.controller.ValidateNicknameParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.controller.ValidateNicknameParams - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.controller.ValidateNicknameParams.response (Runtime class dictionary)