# gui.hangar_presets.obsolete.hangar_presets_reader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.hangar_presets.obsolete.hangar_presets_reader
- **Objects:** 40
- **Updated:** 2026-12-02 11:05:58

## Objects

### gui.hangar_presets.obsolete.hangar_presets_reader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "DefaultPresetReader", 
    "DefaultSubPresetReader", 
    "HangarGuiPreset", 
    "HangarGuiSettings", 
    "IPresetReader", 
    "PresetSettings", 
    "ResMgr", 
    "SoftException", 
    "SpecBattlePresetReader", 
    "_ERR_TEMPLATE"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CONFIG_PATH", 
    "_DefaultPresetReader__readComponents", 
    "_DefaultPresetReader__readGuiHangarConfig", 
    "_DefaultPresetReader__readPresets", 
    "_DefaultPresetReader__readPresetsForQueueTypes", 
    "_DefaultPresetReader__updateComponents", 
    "_getPreset", 
    "_updateItems", 
    "isDefault", 
    "readConfig"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config, presetName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, configPath, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (baseComponents, override)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, presetName, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._updateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, items, queueType, preset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader.isDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader.readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SUB_TYPES_KEY", 
    "_getPreset", 
    "_updateItems", 
    "isDefault"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, presetName, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader._updateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, items, queueType, preset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader.isDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

HangarGuiPreset(visibleComponents, hiddenComponents)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hiddenComponents", 
    "visibleComponents"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new HangarGuiPreset object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new HangarGuiPreset object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset.hiddenComponents

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset.visibleComponents

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

HangarGuiSettings(presets, modes)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modes", 
    "presets"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new HangarGuiSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new HangarGuiSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings.modes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings.presets

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isDefault", 
    "readConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader.isDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader.readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PresetSettings(type, layout, isChangeable)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isChangeable", 
    "layout", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PresetSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PresetSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings.isChangeable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings.layout

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_presets.obsolete.hangar_presets_reader.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Logging and Diagnostics

### gui.hangar_presets.obsolete.hangar_presets_reader.SpecBattlePresetReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_CONFIG_PATH", 
    "_SUB_TYPES_KEY"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.hangar_presets_reader._ERR_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[HangarGUI] {} in the preset '{}'

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset.visibleComponents (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset._make (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset.hiddenComponents (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset._replace (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset._asdict (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader.readConfig (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader.isDefault (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.SpecBattlePresetReader - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings.layout (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings._make (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings.type (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings._replace (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings._asdict (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings.isChangeable (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader._getPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader._updateItems (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader.isDefault (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings._make (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings.presets (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings._replace (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings._asdict (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings - **DECLARES_PROPERTY** -> gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings.modes (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._updateItems (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._getPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader.readConfig (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader.isDefault (Runtime class dictionary)