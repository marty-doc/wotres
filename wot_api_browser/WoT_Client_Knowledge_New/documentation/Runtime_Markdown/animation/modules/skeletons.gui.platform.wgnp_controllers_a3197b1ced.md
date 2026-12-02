# skeletons.gui.platform.wgnp_controllers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.platform.wgnp_controllers
- **Objects:** 25
- **Updated:** 2026-12-02 11:22:47

## Objects

### skeletons.gui.platform.wgnp_controllers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/platform/wgnp_controllers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT_CONTEXT", 
    "IPlatformRequestController", 
    "IWGNPDemoAccRequestController", 
    "IWGNPGeneralRequestController", 
    "IWGNPRequestController", 
    "IWGNPSteamAccRequestController", 
    "absolute_import", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.wgnp_controllers.DEFAULT_CONTEXT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<default_ctx>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### skeletons.gui.platform.wgnp_controllers.IPlatformRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IPlatformRequestController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IPlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IPlatformRequestController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IPlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.addCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.changeNickname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.confirmCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.credentialsAddedTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.getCredentialsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.getCurrentStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.getNicknameStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.statusEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.validateNickname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController.getAccountCountry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "settings"
  ], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPRequestController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.addEmail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.confirmEmail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.emailAddedTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.getEmailStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.statusEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController - **DECLARES_PROPERTY** -> skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.statusEvents (Runtime property descriptor)
- skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController - **DECLARES_PROPERTY** -> skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IWGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers - **IMPORTS** -> wg_async (Runtime module namespace reference)
- skeletons.gui.platform.wgnp_controllers.IWGNPRequestController - **INHERITS** -> skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- skeletons.gui.platform.wgnp_controllers.IWGNPRequestController - **DECLARES_PROPERTY** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController.settings (Runtime property descriptor)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.confirmCredentials (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.addCredentials (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController - **DECLARES_PROPERTY** -> skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.credentialsAddedTime (Runtime property descriptor)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.validateNickname (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.getNicknameStatus (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController - **DECLARES_PROPERTY** -> skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.statusEvents (Runtime property descriptor)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.changeNickname (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.getCredentialsStatus (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IWGNPDemoAccRequestController.getCurrentStatus (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers - **IMPORTS** -> typing (Runtime module namespace reference)
- skeletons.gui.platform.wgnp_controllers.IPlatformRequestController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.platform.wgnp_controllers.IPlatformRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IPlatformRequestController.fini (Runtime class dictionary)
- skeletons.gui.platform.wgnp_controllers.IPlatformRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.wgnp_controllers.IPlatformRequestController.init (Runtime class dictionary)