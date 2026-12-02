# hints.battle.schemas.maps_training

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/hints.battle.schemas.maps_training
- **Objects:** 71
- **Updated:** 2026-12-02 11:18:24

## Objects

### hints.battle.schemas.maps_training

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/hints/battle/schemas/maps_training.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "CHMHistoryType", 
    "CHMLifecycleType", 
    "CHMVisualType", 
    "ClientHintModel", 
    "ClientHintSchema", 
    "ClientHintSoundModel", 
    "ClientHintSoundSchema", 
    "ClientHintTextModel", 
    "ClientHintTextSchema", 
    "CommonHintPropsModel", 
    "CommonHintPropsSchema", 
    "HMCContextType", 
    "HintType", 
    "ISettingsCore", 
    "MTClientHintModel", 
    "MTClientHintPropsModel", 
    "MTClientHintPropsSchema", 
    "MTClientHintSoundModel", 
    "MTClientHintSoundSchema", 
    "MTClientHintTextModel", 
    "MTClientHintTextSchema", 
    "OnceOnlyHints", 
    "absolute_import", 
    "dependency", 
    "enum", 
    "fields", 
    "hintSchema", 
    "mtHintPropsSchema", 
    "mtHintSoundSchema", 
    "mtHintTextSchema", 
    "time_utils", 
    "typing", 
    "validate", 
    "validateHintTextKey"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.maps_training.CHMHistoryType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.maps_training.CHMLifecycleType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.maps_training.CHMVisualType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createVO", 
    "_formatMessage", 
    "_reprArgs", 
    "_sessionProvider", 
    "canBeShown", 
    "createVO", 
    "history", 
    "lifecycle", 
    "sound", 
    "text", 
    "validate", 
    "visual"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintModel", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintModel._createVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintModel._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintModel.canBeShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintModel.createVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintModel.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Security and Validation

### hints.battle.schemas.maps_training.ClientHintSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "historySchema", 
    "soundSchema", 
    "textSchema", 
    "visualSchema"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintSchema"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintSoundModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_createAliveOnly", 
    "_createFx", 
    "_createNotify", 
    "_reprArgs", 
    "aliveOnly", 
    "createAliveOnly", 
    "createFx", 
    "createNotify", 
    "fx", 
    "notify"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintSoundModel._createAliveOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintSoundModel._createFx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintSoundModel._createNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintSoundModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintSoundModel.createAliveOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintSoundModel.createFx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintSoundModel.createNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintSoundSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.ClientHintTextModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_createMessage", 
    "_message", 
    "_reprArgs", 
    "highlight", 
    "key", 
    "message", 
    "raw", 
    "template"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.maps_training.ClientHintTextModel._createMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (raw=, key=, template=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.maps_training.ClientHintTextModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.maps_training.ClientHintTextModel.message

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.ClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.maps_training.ClientHintTextSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.maps_training.CommonHintPropsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_reprArgs", 
    "_uniqueName", 
    "component", 
    "name", 
    "priority", 
    "scope", 
    "skipOverlay", 
    "unique", 
    "uniqueName"
  ], 
  "bases": [
    "dict2model.extensions.battle_type.BattleTypesModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.maps_training.CommonHintPropsModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.CommonHintPropsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.maps_training.CommonHintPropsModel.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.CommonHintPropsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.maps_training.CommonHintPropsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.extensions.battle_type.BattleTypesSchema"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.maps_training.HMCContextType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### hints.battle.schemas.maps_training.HintType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "GOAL", 
    "HINT", 
    "TIMER_GREEN", 
    "TIMER_RED", 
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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.maps_training.HintType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.HintType"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.maps_training.ISettingsCore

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### hints.battle.schemas.maps_training.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### hints.battle.schemas.maps_training.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### hints.battle.schemas.maps_training.MTClientHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createVO"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.MTClientHintModel._createVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.MTClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.MTClientHintPropsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_reprArgs", 
    "hintType"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintPropsModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.MTClientHintPropsModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.MTClientHintPropsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.MTClientHintPropsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintPropsSchema"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.MTClientHintSoundModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_createNotify", 
    "_reprArgs", 
    "notifyNewbie"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintSoundModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.MTClientHintSoundModel._createNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.MTClientHintSoundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.MTClientHintSoundModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.MTClientHintSoundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.MTClientHintSoundSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintSoundSchema"
  ]
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.maps_training.MTClientHintTextModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_message2", 
    "_reprArgs", 
    "key2", 
    "message2"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintTextModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.maps_training.MTClientHintTextModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.maps_training.MTClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.maps_training.MTClientHintTextModel.message2

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.MTClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.maps_training.MTClientHintTextSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintTextSchema"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.maps_training.OnceOnlyHints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.maps_training.mtHintPropsSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "hints.battle.schemas.maps_training.MTClientHintPropsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.maps_training.validateHintTextKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Security and Validation

## Relationships

- hints.battle.schemas.maps_training - **EXPOSES_RUNTIME_INSTANCE** -> hints.battle.schemas.maps_training.MTClientHintPropsSchema (Instance found in module global namespace)
- hints.battle.schemas.maps_training.ClientHintTextModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.maps_training.ClientHintTextModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintTextModel._createMessage (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintTextModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintTextModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintTextModel - **DECLARES_PROPERTY** -> hints.battle.schemas.maps_training.ClientHintTextModel.message (Runtime property descriptor)
- hints.battle.schemas.maps_training.ClientHintModel - **INHERITS** -> hints_common.battle.schemas.base.CommonHintModel (Runtime class __bases__)
- hints.battle.schemas.maps_training.ClientHintModel - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- hints.battle.schemas.maps_training.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintModel._createVO (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintModel.createVO (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintModel._formatMessage (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintModel.canBeShown (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintModel.validate (Runtime class dictionary)
- hints.battle.schemas.maps_training.MTClientHintSoundModel - **INHERITS** -> hints.battle.schemas.base.ClientHintSoundModel (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.MTClientHintSoundModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.MTClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.MTClientHintSoundModel._createNotify (Runtime class dictionary)
- hints.battle.schemas.maps_training - **IMPORTS** -> enum (Runtime module namespace reference)
- hints.battle.schemas.maps_training - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- hints.battle.schemas.maps_training.HintType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- hints.battle.schemas.maps_training.HintType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- hints.battle.schemas.maps_training.HintType - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.HintType._member_type_ (Runtime class dictionary)
- hints.battle.schemas.maps_training.MTClientHintTextSchema - **INHERITS** -> hints.battle.schemas.base.ClientHintTextSchema (Runtime class __bases__)
- hints.battle.schemas.maps_training - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- hints.battle.schemas.maps_training.MTClientHintSoundSchema - **INHERITS** -> hints.battle.schemas.base.ClientHintSoundSchema (Runtime class __bases__)
- hints.battle.schemas.maps_training.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.clearStorages (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_PROPERTY** -> hints.battle.schemas.maps_training.ISettingsCore.isReady (Runtime property descriptor)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.revertSettings (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.applySetting (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.fini (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.applyStorages (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_PROPERTY** -> hints.battle.schemas.maps_training.ISettingsCore.interfaceScale (Runtime property descriptor)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.packSettings (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.isSettingChanged (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.clear (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_PROPERTY** -> hints.battle.schemas.maps_training.ISettingsCore.serverSettings (Runtime property descriptor)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.init (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.previewSetting (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.getSetting (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.getApplyMethod (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_PROPERTY** -> hints.battle.schemas.maps_training.ISettingsCore.storages (Runtime property descriptor)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_PROPERTY** -> hints.battle.schemas.maps_training.ISettingsCore.options (Runtime property descriptor)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.applySettings (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ISettingsCore.confirmChanges (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintPropsSchema - **INHERITS** -> hints_common.battle.schemas.base.CommonHintPropsSchema (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintModel - **INHERITS** -> hints.battle.schemas.base.ClientHintModel (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.MTClientHintModel._createVO (Runtime class dictionary)
- hints.battle.schemas.maps_training.CommonHintPropsModel - **INHERITS** -> dict2model.extensions.battle_type.BattleTypesModel (Runtime class __bases__)
- hints.battle.schemas.maps_training.CommonHintPropsModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.CommonHintPropsModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.CommonHintPropsModel - **DECLARES_PROPERTY** -> hints.battle.schemas.maps_training.CommonHintPropsModel.uniqueName (Runtime property descriptor)
- hints.battle.schemas.maps_training - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- hints.battle.schemas.maps_training.MTClientHintTextModel - **INHERITS** -> hints.battle.schemas.base.ClientHintTextModel (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintTextModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.MTClientHintTextModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.MTClientHintTextModel - **DECLARES_PROPERTY** -> hints.battle.schemas.maps_training.MTClientHintTextModel.message2 (Runtime property descriptor)
- hints.battle.schemas.maps_training.ClientHintTextSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.maps_training - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- hints.battle.schemas.maps_training.ClientHintSoundModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.maps_training.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintSoundModel._createAliveOnly (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintSoundModel.createNotify (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintSoundModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintSoundModel._createFx (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintSoundModel.createAliveOnly (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintSoundModel.createFx (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.ClientHintSoundModel._createNotify (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSchema - **INHERITS** -> hints_common.battle.schemas.base.CommonHintSchema (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintPropsModel - **INHERITS** -> hints_common.battle.schemas.base.CommonHintPropsModel (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintPropsModel - **DECLARES_METHOD** -> hints.battle.schemas.maps_training.MTClientHintPropsModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training - **IMPORTS** -> typing (Runtime module namespace reference)
- hints.battle.schemas.maps_training.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- hints.battle.schemas.maps_training.CommonHintPropsSchema - **INHERITS** -> dict2model.extensions.battle_type.BattleTypesSchema (Runtime class __bases__)