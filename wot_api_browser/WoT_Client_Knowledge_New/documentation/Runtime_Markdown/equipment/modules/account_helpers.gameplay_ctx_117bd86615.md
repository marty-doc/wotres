# account_helpers.gameplay_ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.gameplay_ctx
- **Objects:** 32
- **Updated:** 2026-12-02 10:57:14

## Objects

### account_helpers.gameplay_ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/gameplay_ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ArenaType", 
    "ENABLED_ARENA_EPIC_NAMES", 
    "ENABLED_ARENA_GAMEPLAY_NAMES", 
    "ISettingsCore", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "_ASSAULT2_GP_NAME", 
    "_setMask", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "getDefaultMask", 
    "getMask", 
    "isCreationEnabled", 
    "setMaskByNames"
  ]
}

### account_helpers.gameplay_ctx.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.gameplay_ctx.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### account_helpers.gameplay_ctx.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.gameplay_ctx.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### account_helpers.gameplay_ctx._ASSAULT2_GP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

assault2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### account_helpers.gameplay_ctx._setMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameplayMask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.gameplay_ctx.getDefaultMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.gameplay_ctx.getMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.gameplay_ctx.isCreationEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameplayName, isEpic)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.gameplay_ctx.setMaskByNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- account_helpers.gameplay_ctx - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.gameplay_ctx - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- account_helpers.gameplay_ctx.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.clearStorages (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.gameplay_ctx.ISettingsCore.isReady (Runtime property descriptor)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.revertSettings (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.applySetting (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.fini (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.applyStorages (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.gameplay_ctx.ISettingsCore.interfaceScale (Runtime property descriptor)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.packSettings (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.isSettingChanged (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.clear (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.gameplay_ctx.ISettingsCore.serverSettings (Runtime property descriptor)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.init (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.previewSetting (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.getSetting (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.getApplyMethod (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.gameplay_ctx.ISettingsCore.storages (Runtime property descriptor)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.gameplay_ctx.ISettingsCore.options (Runtime property descriptor)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.applySettings (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore - **DECLARES_METHOD** -> account_helpers.gameplay_ctx.ISettingsCore.confirmChanges (Runtime class dictionary)
- account_helpers.gameplay_ctx - **IMPORTS** -> constants (Runtime module namespace reference)