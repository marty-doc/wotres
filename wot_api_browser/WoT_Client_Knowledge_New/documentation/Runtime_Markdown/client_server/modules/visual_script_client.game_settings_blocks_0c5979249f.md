# visual_script_client.game_settings_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.game_settings_blocks
- **Objects:** 85
- **Updated:** 2026-12-02 11:23:36

## Objects

### visual_script_client.game_settings_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/game_settings_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "Dictionary", 
    "EDITOR_TYPE", 
    "GameSettingsMeta", 
    "GetGameSetting", 
    "IS_VS_EDITOR", 
    "ISettingsCore", 
    "InitParam", 
    "Meta", 
    "OnGameSettingsChanged", 
    "OnWindowAccessibilityChanged", 
    "SLOT_TYPE", 
    "TunableEventBlock", 
    "Windowing", 
    "absolute_import", 
    "arrayOf", 
    "buildStrKeysValue", 
    "dependency", 
    "errorVScript", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### visual_script_client.game_settings_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Security and Validation, XML and Game Configuration

### visual_script_client.game_settings_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Security and Validation, XML and Game Configuration

### visual_script_client.game_settings_blocks.Dictionary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "vs_aspects", 
    "vs_connectionColor", 
    "vs_fromString", 
    "vs_toString"
  ], 
  "bases": [
    "visual_script.type.VScriptType", 
    "__builtin__.dict"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Dictionary.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Dictionary"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Dictionary.vs_connectionColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Dictionary"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Dictionary.vs_fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, str_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Dictionary"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Dictionary.vs_toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Dictionary"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.EDITOR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.GameSettingsMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.GameSettingsMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.GameSettingsMeta"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.GameSettingsMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.GameSettingsMeta"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.GameSettingsMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.GameSettingsMeta"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.GameSettingsMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.GameSettingsMeta"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.GetGameSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getValue", 
    "_settingTypes", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.game_settings_blocks.GameSettingsMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.GetGameSetting._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.GetGameSetting"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.GetGameSetting.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.GetGameSetting"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.IS_VS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.InitParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Meta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.OnGameSettingsChanged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "_onSettingsChanged", 
    "onFinishScript", 
    "onStartScript", 
    "settingsCore"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.game_settings_blocks.GameSettingsMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.OnGameSettingsChanged._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.OnGameSettingsChanged"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.OnGameSettingsChanged._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.OnGameSettingsChanged"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.OnGameSettingsChanged.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.OnGameSettingsChanged"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.OnGameSettingsChanged.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.OnGameSettingsChanged"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_onWindowAccessibilityChanged", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.game_settings_blocks.GameSettingsMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged._onWindowAccessibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isWindowAccessible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.TunableEventBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_isReady", 
    "_push", 
    "eventProcessor", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.TunableEventBlock._isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.TunableEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.TunableEventBlock._push

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.TunableEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.TunableEventBlock.eventProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.TunableEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Resources and Configuration

### visual_script_client.game_settings_blocks.TunableEventBlock.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.game_settings_blocks.TunableEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Security and Validation

### visual_script_client.game_settings_blocks.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.buildStrKeysValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.game_settings_blocks.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- visual_script_client.game_settings_blocks.GameSettingsMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.game_settings_blocks.GameSettingsMeta - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.GameSettingsMeta.blockCategory (Runtime class dictionary)
- visual_script_client.game_settings_blocks.GameSettingsMeta - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.GameSettingsMeta.blockColor (Runtime class dictionary)
- visual_script_client.game_settings_blocks.GameSettingsMeta - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.GameSettingsMeta.blockAspects (Runtime class dictionary)
- visual_script_client.game_settings_blocks.GameSettingsMeta - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.GameSettingsMeta.blockIcon (Runtime class dictionary)
- visual_script_client.game_settings_blocks.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.game_settings_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.game_settings_blocks.OnGameSettingsChanged - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.game_settings_blocks.OnGameSettingsChanged - **INHERITS** -> visual_script_client.game_settings_blocks.GameSettingsMeta (Runtime class __bases__)
- visual_script_client.game_settings_blocks.OnGameSettingsChanged - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.OnGameSettingsChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnGameSettingsChanged - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.OnGameSettingsChanged._onSettingsChanged (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnGameSettingsChanged - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.OnGameSettingsChanged._callOutput (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnGameSettingsChanged - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.OnGameSettingsChanged.onStartScript (Runtime class dictionary)
- visual_script_client.game_settings_blocks - **IMPORTS** -> Windowing (Runtime module namespace reference)
- visual_script_client.game_settings_blocks.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.clearStorages (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_PROPERTY** -> visual_script_client.game_settings_blocks.ISettingsCore.isReady (Runtime property descriptor)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.revertSettings (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.applySetting (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.fini (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.applyStorages (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_PROPERTY** -> visual_script_client.game_settings_blocks.ISettingsCore.interfaceScale (Runtime property descriptor)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.packSettings (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.isSettingChanged (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.clear (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_PROPERTY** -> visual_script_client.game_settings_blocks.ISettingsCore.serverSettings (Runtime property descriptor)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.init (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.previewSetting (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.getSetting (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.getApplyMethod (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_PROPERTY** -> visual_script_client.game_settings_blocks.ISettingsCore.storages (Runtime property descriptor)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_PROPERTY** -> visual_script_client.game_settings_blocks.ISettingsCore.options (Runtime property descriptor)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.applySettings (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.ISettingsCore.confirmChanges (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged - **INHERITS** -> visual_script_client.game_settings_blocks.GameSettingsMeta (Runtime class __bases__)
- visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged.onStartScript (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged._onWindowAccessibilityChanged (Runtime class dictionary)
- visual_script_client.game_settings_blocks.TunableEventBlock - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.game_settings_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.TunableEventBlock._push (Runtime class dictionary)
- visual_script_client.game_settings_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.TunableEventBlock.validate (Runtime class dictionary)
- visual_script_client.game_settings_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script_client.game_settings_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Dictionary - **INHERITS** -> visual_script.type.VScriptType (Runtime class __bases__)
- visual_script_client.game_settings_blocks.Dictionary - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- visual_script_client.game_settings_blocks.Dictionary - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Dictionary.vs_fromString (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Dictionary - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Dictionary.vs_toString (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Dictionary - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Dictionary.vs_connectionColor (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Dictionary - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Dictionary.vs_aspects (Runtime class dictionary)
- visual_script_client.game_settings_blocks.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.game_settings_blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- visual_script_client.game_settings_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.game_settings_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.game_settings_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.game_settings_blocks.GetGameSetting - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.game_settings_blocks.GetGameSetting - **INHERITS** -> visual_script_client.game_settings_blocks.GameSettingsMeta (Runtime class __bases__)
- visual_script_client.game_settings_blocks.GetGameSetting - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.GetGameSetting.initParams (Runtime class dictionary)
- visual_script_client.game_settings_blocks.GetGameSetting - **DECLARES_METHOD** -> visual_script_client.game_settings_blocks.GetGameSetting._getValue (Runtime class dictionary)