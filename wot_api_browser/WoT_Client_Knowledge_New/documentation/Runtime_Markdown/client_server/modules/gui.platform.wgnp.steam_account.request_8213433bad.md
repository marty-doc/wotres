# gui.platform.wgnp.steam_account.request

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.platform.wgnp.steam_account.request
- **Objects:** 27
- **Updated:** 2026-12-02 11:15:03

## Objects

### gui.platform.wgnp.steam_account.request

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/wgnp/steam_account/request.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AddEmailParams", 
    "ConfirmEmailParams", 
    "EmailStatusParams", 
    "Params", 
    "WGNPSteamAccEmailAddResponse", 
    "WGNPSteamAccEmailConfirmResponse", 
    "WG_GAMES"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.AddEmailParams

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

### gui.platform.wgnp.steam_account.request.AddEmailParams.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.steam_account.request.AddEmailParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.ConfirmEmailParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "headers", 
    "method", 
    "response", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.ConfirmEmailParams.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.steam_account.request.ConfirmEmailParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.EmailStatusParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "headers", 
    "method", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.Params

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

### gui.platform.wgnp.steam_account.request.Params._addHost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.steam_account.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.Params._prepareHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.steam_account.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.Params._prepareUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.steam_account.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.Params.encodePostData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.steam_account.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.Params.getHash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.steam_account.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.Params.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.steam_account.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "isEmailBannedInCountry", 
    "isEmailForbidden", 
    "isEmailInvalid", 
    "isEmailMaxLength", 
    "isEmailMinLength", 
    "isEmailRestrictedByCountry", 
    "isRequestLimitExceeded", 
    "requestRestrictedUntilTime"
  ], 
  "bases": [
    "gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailBannedInCountry

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailInvalid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailMaxLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailMinLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailRestrictedByCountry

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isRequestLimitExceeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.requestRestrictedUntilTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isConfirmationCodeDeactivated", 
    "isConfirmationCodeExpired", 
    "isConfirmationCodeIncorrect"
  ], 
  "bases": [
    "gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeDeactivated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeExpired

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeIncorrect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.steam_account.request.WG_GAMES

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

- gui.platform.wgnp.steam_account.request.AddEmailParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.steam_account.request.AddEmailParams - **DECLARES_METHOD** -> gui.platform.wgnp.steam_account.request.AddEmailParams.response (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.ConfirmEmailParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.steam_account.request.ConfirmEmailParams - **DECLARES_METHOD** -> gui.platform.wgnp.steam_account.request.ConfirmEmailParams.response (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.EmailStatusParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse - **INHERITS** -> gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse (Runtime class __bases__)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeDeactivated (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeIncorrect (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailConfirmResponse.isConfirmationCodeExpired (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.Params - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.steam_account.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.steam_account.request.Params._addHost (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.steam_account.request.Params.encodePostData (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.steam_account.request.Params.response (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.steam_account.request.Params._prepareUrl (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.steam_account.request.Params._prepareHeaders (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.steam_account.request.Params.getHash (Runtime class dictionary)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse - **INHERITS** -> gui.platform.wgnp.steam_account.response.WGNPSteamEmailActionResponse (Runtime class __bases__)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.requestRestrictedUntilTime (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isRequestLimitExceeded (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailInvalid (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailMaxLength (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailMinLength (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailForbidden (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailBannedInCountry (Runtime property descriptor)
- gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse - **DECLARES_PROPERTY** -> gui.platform.wgnp.steam_account.request.WGNPSteamAccEmailAddResponse.isEmailRestrictedByCountry (Runtime property descriptor)