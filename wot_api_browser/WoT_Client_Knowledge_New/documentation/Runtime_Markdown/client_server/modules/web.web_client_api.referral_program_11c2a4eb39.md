# web.web_client_api.referral_program

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.referral_program
- **Objects:** 20
- **Updated:** 2026-12-02 11:23:43

## Objects

### web.web_client_api.referral_program

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/referral_program/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "Field", 
    "IReferralProgramController", 
    "ReferralProgramWebApi", 
    "W2CSchema", 
    "_CloseReferralProgramViewSchema", 
    "_OpenContentPage", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.referral_program.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.referral_program.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.referral_program.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.referral_program.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.referral_program.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.referral_program.IReferralProgramController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getBubbleCount", 
    "isEnabled", 
    "isFirstIndication", 
    "isNewReferralSeason", 
    "onReferralProgramUpdated", 
    "onReferralStateChanged", 
    "setReferralHardDisabled", 
    "updateBubble"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.referral_program.IReferralProgramController.getBubbleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.referral_program.IReferralProgramController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.referral_program.IReferralProgramController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.referral_program.IReferralProgramController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.referral_program.IReferralProgramController.isFirstIndication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.referral_program.IReferralProgramController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.referral_program.IReferralProgramController.isNewReferralSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.referral_program.IReferralProgramController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.referral_program.IReferralProgramController.setReferralHardDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDisabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.referral_program.IReferralProgramController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.referral_program.IReferralProgramController.updateBubble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.referral_program.IReferralProgramController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.referral_program.ReferralProgramWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ReferralProgramWebApi__referralCtrl", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "closeReferralProgramView", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.referral_program.ReferralProgramWebApi.closeReferralProgramView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.referral_program.ReferralProgramWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.referral_program.ReferralProgramWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.referral_program.ReferralProgramWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.referral_program.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.referral_program._CloseReferralProgramViewSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.referral_program._OpenContentPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "url"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.referral_program.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.referral_program.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.referral_program.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.referral_program.IReferralProgramController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.referral_program.IReferralProgramController - **DECLARES_PROPERTY** -> web.web_client_api.referral_program.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- web.web_client_api.referral_program.IReferralProgramController - **DECLARES_PROPERTY** -> web.web_client_api.referral_program.IReferralProgramController.isEnabled (Runtime property descriptor)
- web.web_client_api.referral_program.IReferralProgramController - **DECLARES_METHOD** -> web.web_client_api.referral_program.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- web.web_client_api.referral_program.IReferralProgramController - **DECLARES_METHOD** -> web.web_client_api.referral_program.IReferralProgramController.updateBubble (Runtime class dictionary)
- web.web_client_api.referral_program.IReferralProgramController - **DECLARES_METHOD** -> web.web_client_api.referral_program.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- web.web_client_api.referral_program.IReferralProgramController - **DECLARES_METHOD** -> web.web_client_api.referral_program.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- web.web_client_api.referral_program.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.referral_program.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.referral_program.Field - **DECLARES_METHOD** -> web.web_client_api.referral_program.Field.hasType (Runtime class dictionary)
- web.web_client_api.referral_program.Field - **DECLARES_METHOD** -> web.web_client_api.referral_program.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.referral_program.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.referral_program - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.referral_program.ReferralProgramWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.referral_program.ReferralProgramWebApi - **DECLARES_METHOD** -> web.web_client_api.referral_program.ReferralProgramWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.referral_program.ReferralProgramWebApi - **DECLARES_METHOD** -> web.web_client_api.referral_program.ReferralProgramWebApi.closeReferralProgramView (Runtime class dictionary)
- web.web_client_api.referral_program._OpenContentPage - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.referral_program._CloseReferralProgramViewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)