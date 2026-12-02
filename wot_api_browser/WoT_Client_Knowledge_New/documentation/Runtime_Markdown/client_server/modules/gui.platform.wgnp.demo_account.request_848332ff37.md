# gui.platform.wgnp.demo_account.request

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.platform.wgnp.demo_account.request
- **Objects:** 72
- **Updated:** 2026-12-02 11:15:01

## Objects

### gui.platform.wgnp.demo_account.request

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/wgnp/demo_account/request.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AddCredentialsParams", 
    "ChangeNicknameParams", 
    "ConfirmCredentialsParams", 
    "ContentType", 
    "CredentialsStatusParams", 
    "NicknameStatusParams", 
    "Params", 
    "ValidateNicknameParams", 
    "WGNPDemoAccChangeNicknameResponse", 
    "WGNPDemoAccCredentialsAddResponse", 
    "WGNPDemoAccCredentialsConfirmResponse", 
    "WGNPDemoAccValidateNicknameResponse", 
    "WG_GAMES"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.AddCredentialsParams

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.AddCredentialsParams.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.request.AddCredentialsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.ChangeNicknameParams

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.ChangeNicknameParams.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.request.ChangeNicknameParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.ConfirmCredentialsParams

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.ConfirmCredentialsParams.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.request.ConfirmCredentialsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.ContentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FORM_DATA", 
    "FORM_URLENCODED", 
    "JSON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.ContentType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.request.ContentType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.CredentialsStatusParams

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.NicknameStatusParams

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.Params

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_addHost", 
    "_prepareHeaders", 
    "_prepareUrl", 
    "addUserAgentHeader", 
    "auth", 
    "encodePostData", 
    "getHash", 
    "headers", 
    "method", 
    "postData", 
    "proofOfWorkURL", 
    "queryParams", 
    "response", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.Params._addHost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.Params._prepareHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.Params._prepareUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.Params.encodePostData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.Params.getHash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.Params.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.ValidateNicknameParams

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.ValidateNicknameParams.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.demo_account.request.ValidateNicknameParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "isAuthTokenDenied", 
    "isAuthTokenExpired", 
    "isCostEmpty", 
    "isCostInvalid", 
    "isCurrencyBanned", 
    "isFreeCostUnavailable", 
    "isGameEmpty", 
    "isGameInvalid", 
    "isNEGold", 
    "isNameEmpty", 
    "isNameExists", 
    "isNameForbidden", 
    "isNameInvalid", 
    "isNameMaxLength", 
    "isNameMinLength", 
    "isNeedNicknameStatusCheck", 
    "isRequestTimeout", 
    "isTimeout", 
    "isViaMaxLength"
  ], 
  "bases": [
    "gui.platform.base.response.PlatformResponse"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isAuthTokenDenied

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isAuthTokenExpired

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isCostEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isCostInvalid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isCurrencyBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isFreeCostUnavailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isGameEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isGameInvalid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNEGold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameInvalid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameMaxLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameMinLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNeedNicknameStatusCheck

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isRequestTimeout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isTimeout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isViaMaxLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "isCredentialsNotFound", 
    "isLoginEmpty", 
    "isLoginInvalid", 
    "isLoginMaxLength", 
    "isLoginMinLength", 
    "isPasswordEmpty", 
    "isPasswordInvalid", 
    "isPasswordMaxLength", 
    "isPasswordMinLength", 
    "isPasswordWeak", 
    "isRequestLimitExceeded", 
    "isRestrictedByCountryPolicy", 
    "requestRestrictedUntilTime"
  ], 
  "bases": [
    "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isCredentialsNotFound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginInvalid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginMaxLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginMinLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordInvalid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordMaxLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordMinLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordWeak

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isRequestLimitExceeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isRestrictedByCountryPolicy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.requestRestrictedUntilTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "isCodeEmpty", 
    "isConfirmationCodeDeactivated", 
    "isConfirmationCodeExpired", 
    "isConfirmationCodeIncorrect", 
    "isFormInvalid", 
    "isInvalidChoice", 
    "isSpaGenericConflict", 
    "isSpaWeakPassword"
  ], 
  "bases": [
    "gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isCodeEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeDeactivated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeExpired

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeIncorrect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isFormInvalid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isInvalidChoice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isSpaGenericConflict

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isSpaWeakPassword

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "isBanned", 
    "isInvalid", 
    "isMaxLength", 
    "isMinLength", 
    "isOccupied", 
    "spaId", 
    "suggestions"
  ], 
  "bases": [
    "gui.platform.base.response.PlatformResponse"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isInvalid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isMaxLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isMinLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isOccupied

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.spaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.suggestions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.demo_account.request.WG_GAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "BLITZ", 
    "GENERALS", 
    "MOB", 
    "TANKS", 
    "WARPLANES", 
    "WARSHIPS", 
    "WEB"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.platform.wgnp.demo_account.request.NicknameStatusParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.ChangeNicknameParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.ChangeNicknameParams - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.request.ChangeNicknameParams.response (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse - **INHERITS** -> gui.platform.base.response.PlatformResponse (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.suggestions (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isMinLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.spaId (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isOccupied (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccValidateNicknameResponse.isBanned (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **INHERITS** -> gui.platform.base.response.PlatformResponse (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameMinLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isAuthTokenDenied (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isFreeCostUnavailable (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameForbidden (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isRequestTimeout (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isCurrencyBanned (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameExists (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isGameInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isCostEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNEGold (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isGameEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isViaMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isAuthTokenExpired (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isTimeout (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNameEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isCostInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccChangeNicknameResponse.isNeedNicknameStatusCheck (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.ConfirmCredentialsParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.ConfirmCredentialsParams - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.request.ConfirmCredentialsParams.response (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.CredentialsStatusParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **INHERITS** -> gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isRequestLimitExceeded (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.requestRestrictedUntilTime (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isCredentialsNotFound (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordMinLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginMinLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordWeak (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginMaxLength (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isPasswordInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isLoginInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsAddResponse.isRestrictedByCountryPolicy (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.Params - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.request.Params._addHost (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.request.Params.encodePostData (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.request.Params.response (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.request.Params._prepareUrl (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.request.Params._prepareHeaders (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.request.Params.getHash (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.ValidateNicknameParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.ValidateNicknameParams - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.request.ValidateNicknameParams.response (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.ContentType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.ContentType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.ContentType - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.request.ContentType._member_type_ (Runtime class dictionary)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse - **INHERITS** -> gui.platform.wgnp.demo_account.response.WGNPDemoAccCredentialsActionResponse (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isSpaGenericConflict (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isCodeEmpty (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isFormInvalid (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeDeactivated (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeIncorrect (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isSpaWeakPassword (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isConfirmationCodeExpired (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.demo_account.request.WGNPDemoAccCredentialsConfirmResponse.isInvalidChoice (Runtime property descriptor)
- gui.platform.wgnp.demo_account.request.AddCredentialsParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.demo_account.request.AddCredentialsParams - **DECLARES_METHOD** -> gui.platform.wgnp.demo_account.request.AddCredentialsParams.response (Runtime class dictionary)