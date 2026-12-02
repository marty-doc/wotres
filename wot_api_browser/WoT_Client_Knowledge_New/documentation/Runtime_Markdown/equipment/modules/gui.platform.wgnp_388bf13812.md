# gui.platform.wgnp

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.platform.wgnp
- **Objects:** 39
- **Updated:** 2026-12-02 11:15:00

## Objects

### gui.platform.wgnp

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/wgnp/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "IWGNPDemoAccRequestController", 
    "IWGNPGeneralRequestController", 
    "IWGNPSteamAccRequestController", 
    "WGNPDemoAccRequestController", 
    "WGNPGeneralRequestController", 
    "WGNPSteamAccRequestController", 
    "base", 
    "demo_account", 
    "general", 
    "getWGNPRequestControllers", 
    "steam_account", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.wgnp.IWGNPDemoAccRequestController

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

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPDemoAccRequestController.addCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPDemoAccRequestController.changeNickname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPDemoAccRequestController.confirmCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPDemoAccRequestController.credentialsAddedTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPDemoAccRequestController.getCredentialsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPDemoAccRequestController.getCurrentStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPDemoAccRequestController.getNicknameStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPDemoAccRequestController.statusEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.platform.wgnp.IWGNPDemoAccRequestController.validateNickname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPGeneralRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getAccountCountry"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPGeneralRequestController.getAccountCountry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.IWGNPGeneralRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPSteamAccRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addEmail", 
    "confirmEmail", 
    "emailAddedTime", 
    "getEmailStatus", 
    "statusEvents"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPSteamAccRequestController.addEmail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPSteamAccRequestController.confirmEmail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPSteamAccRequestController.emailAddedTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPSteamAccRequestController.getEmailStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.IWGNPSteamAccRequestController.statusEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.platform.wgnp.WGNPDemoAccRequestController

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

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPDemoAccRequestController._checkIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPDemoAccRequestController._getStatusTokensSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPDemoAccRequestController._renameRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPDemoAccRequestController.addCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPDemoAccRequestController.changeNickname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPDemoAccRequestController.confirmCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPDemoAccRequestController.credentialsAddedTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPDemoAccRequestController.getCredentialsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPDemoAccRequestController.getNicknameStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPDemoAccRequestController.validateNickname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPGeneralRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getAccountCountry"
  ], 
  "bases": [
    "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
    "gui.platform.wgnp.base.controller.WGNPRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPGeneralRequestController.getAccountCountry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPGeneralRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPSteamAccRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getStatusTokensSettings", 
    "addEmail", 
    "confirmEmail", 
    "emailAddedTime", 
    "getEmailStatus"
  ], 
  "bases": [
    "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
    "gui.platform.wgnp.base.controller.WGNPRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPSteamAccRequestController._getStatusTokensSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPSteamAccRequestController.addEmail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPSteamAccRequestController.confirmEmail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPSteamAccRequestController.emailAddedTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.WGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.WGNPSteamAccRequestController.getEmailStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.WGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.wgnp.getWGNPRequestControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

## Relationships

- gui.platform.wgnp - **IMPORTS** -> gui.platform.wgnp.demo_account (Runtime module namespace reference)
- gui.platform.wgnp.WGNPGeneralRequestController - **INHERITS** -> gui.platform.base.statuses.controller_mixin.StatusesMixin (Runtime class __bases__)
- gui.platform.wgnp.WGNPGeneralRequestController - **INHERITS** -> gui.platform.wgnp.base.controller.WGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.WGNPGeneralRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController (Runtime class __bases__)
- gui.platform.wgnp.WGNPGeneralRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController - **INHERITS** -> gui.platform.base.statuses.controller_mixin.StatusesMixin (Runtime class __bases__)
- gui.platform.wgnp.WGNPDemoAccRequestController - **INHERITS** -> gui.platform.wgnp.base.controller.WGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.WGNPDemoAccRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController (Runtime class __bases__)
- gui.platform.wgnp.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPDemoAccRequestController.confirmCredentials (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPDemoAccRequestController.addCredentials (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.WGNPDemoAccRequestController.credentialsAddedTime (Runtime property descriptor)
- gui.platform.wgnp.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPDemoAccRequestController.changeNickname (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPDemoAccRequestController.validateNickname (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPDemoAccRequestController.getNicknameStatus (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPDemoAccRequestController._renameRequest (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPDemoAccRequestController._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPDemoAccRequestController._checkIsEnabled (Runtime class dictionary)
- gui.platform.wgnp.WGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPDemoAccRequestController.getCredentialsStatus (Runtime class dictionary)
- gui.platform.wgnp - **IMPORTS** -> gui.platform.wgnp.general (Runtime module namespace reference)
- gui.platform.wgnp.IWGNPGeneralRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.IWGNPGeneralRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.IWGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- gui.platform.wgnp.IWGNPSteamAccRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.IWGNPSteamAccRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.IWGNPSteamAccRequestController.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.IWGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- gui.platform.wgnp.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.IWGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- gui.platform.wgnp.IWGNPSteamAccRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.IWGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- gui.platform.wgnp.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.IWGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- gui.platform.wgnp - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.wgnp - **IMPORTS** -> gui.platform.wgnp.base (Runtime module namespace reference)
- gui.platform.wgnp.WGNPSteamAccRequestController - **INHERITS** -> gui.platform.base.statuses.controller_mixin.StatusesMixin (Runtime class __bases__)
- gui.platform.wgnp.WGNPSteamAccRequestController - **INHERITS** -> gui.platform.wgnp.base.controller.WGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.WGNPSteamAccRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController (Runtime class __bases__)
- gui.platform.wgnp.WGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- gui.platform.wgnp.WGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- gui.platform.wgnp.WGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPSteamAccRequestController._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.WGNPSteamAccRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.WGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- gui.platform.wgnp.WGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.WGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- gui.platform.wgnp - **IMPORTS** -> gui.platform.wgnp.steam_account (Runtime module namespace reference)
- gui.platform.wgnp.IWGNPDemoAccRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.IWGNPDemoAccRequestController.confirmCredentials (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.IWGNPDemoAccRequestController.addCredentials (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.IWGNPDemoAccRequestController.credentialsAddedTime (Runtime property descriptor)
- gui.platform.wgnp.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.IWGNPDemoAccRequestController.validateNickname (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.IWGNPDemoAccRequestController.getNicknameStatus (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.IWGNPDemoAccRequestController.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.IWGNPDemoAccRequestController.changeNickname (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.IWGNPDemoAccRequestController.getCredentialsStatus (Runtime class dictionary)
- gui.platform.wgnp.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.IWGNPDemoAccRequestController.getCurrentStatus (Runtime class dictionary)