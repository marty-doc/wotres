# gui.referral_program

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.referral_program
- **Objects:** 19
- **Updated:** 2026-12-02 11:15:58

## Objects

### gui.referral_program

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/referral_program.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "REFERRAL_PROGRAM_SOUNDS", 
    "SystemMessages", 
    "URLMacros", 
    "absolute_import", 
    "adisp_process", 
    "event_dispatcher", 
    "helpers", 
    "showGetVehiclePage", 
    "showInventoryMsg", 
    "showReferralProgramWindow"
  ]
}

**Additional Topics:** User Interface

### gui.referral_program.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.referral_program.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.referral_program.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.referral_program.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.referral_program.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.referral_program.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.referral_program.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.referral_program.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.referral_program.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.referral_program.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.referral_program.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.referral_program.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.referral_program.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.referral_program.REFERRAL_PROGRAM_SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "RECRUITER_AWARD"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, User Interface

### gui.referral_program.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.referral_program.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.referral_program.URLMacros"
}

**Additional Topics:** User Interface

### gui.referral_program.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.referral_program.URLMacros"
}

**Additional Topics:** User Interface

### gui.referral_program.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.referral_program.URLMacros"
}

**Additional Topics:** User Interface

### gui.referral_program.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.referral_program.URLMacros"
}

**Additional Topics:** User Interface

### gui.referral_program.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.referral_program.URLMacros"
}

**Additional Topics:** User Interface

### gui.referral_program.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.referral_program.showGetVehiclePage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.referral_program.showInventoryMsg

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.referral_program.showReferralProgramWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.referral_program.REFERRAL_PROGRAM_SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.referral_program.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.referral_program.CONST_CONTAINER - **DECLARES_METHOD** -> gui.referral_program.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.referral_program.CONST_CONTAINER - **DECLARES_METHOD** -> gui.referral_program.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.referral_program.CONST_CONTAINER - **DECLARES_METHOD** -> gui.referral_program.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.referral_program.CONST_CONTAINER - **DECLARES_METHOD** -> gui.referral_program.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.referral_program.CONST_CONTAINER - **DECLARES_METHOD** -> gui.referral_program.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.referral_program.CONST_CONTAINER - **DECLARES_METHOD** -> gui.referral_program.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.referral_program - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.referral_program - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.referral_program - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers (Runtime module namespace reference)
- gui.referral_program.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.referral_program.URLMacros - **DECLARES_METHOD** -> gui.referral_program.URLMacros.parse (Runtime class dictionary)
- gui.referral_program.URLMacros - **DECLARES_METHOD** -> gui.referral_program.URLMacros.clear (Runtime class dictionary)
- gui.referral_program.URLMacros - **DECLARES_METHOD** -> gui.referral_program.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.referral_program.URLMacros - **DECLARES_METHOD** -> gui.referral_program.URLMacros.hasMarcos (Runtime class dictionary)
- gui.referral_program.URLMacros - **DECLARES_METHOD** -> gui.referral_program.URLMacros._replace (Runtime class dictionary)