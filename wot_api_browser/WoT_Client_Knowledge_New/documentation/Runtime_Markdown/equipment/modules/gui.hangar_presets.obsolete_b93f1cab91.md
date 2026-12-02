# gui.hangar_presets.obsolete

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.hangar_presets.obsolete
- **Objects:** 13
- **Updated:** 2026-12-02 11:05:57

## Objects

### gui.hangar_presets.obsolete

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_presets/obsolete/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DefaultPresetReader", 
    "SpecBattlePresetReader", 
    "hangar_gui_config", 
    "hangar_gui_helpers", 
    "hangar_gui_sf_controller", 
    "hangar_presets_getters", 
    "hangar_presets_reader", 
    "registerHangarPresetsReader"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.DefaultPresetReader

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

### gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config, presetName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, configPath, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__updateComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (baseComponents, override)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.hangar_presets.obsolete.DefaultPresetReader._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, presetName, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.DefaultPresetReader._updateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, items, queueType, preset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.DefaultPresetReader.isDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_presets.obsolete.DefaultPresetReader.readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_presets.obsolete.SpecBattlePresetReader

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

### gui.hangar_presets.obsolete.registerHangarPresetsReader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reader)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- gui.hangar_presets.obsolete.SpecBattlePresetReader - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader (Runtime class __bases__)
- gui.hangar_presets.obsolete - **IMPORTS** -> gui.hangar_presets.obsolete.hangar_gui_helpers (Runtime module namespace reference)
- gui.hangar_presets.obsolete - **IMPORTS** -> gui.hangar_presets.obsolete.hangar_presets_getters (Runtime module namespace reference)
- gui.hangar_presets.obsolete.DefaultPresetReader - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader (Runtime class __bases__)
- gui.hangar_presets.obsolete.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readComponents (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.DefaultPresetReader._updateItems (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__updateComponents (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.DefaultPresetReader._getPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.DefaultPresetReader.readConfig (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readPresets (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader - **DECLARES_METHOD** -> gui.hangar_presets.obsolete.DefaultPresetReader.isDefault (Runtime class dictionary)
- gui.hangar_presets.obsolete - **IMPORTS** -> gui.hangar_presets.obsolete.hangar_gui_sf_controller (Runtime module namespace reference)
- gui.hangar_presets.obsolete - **IMPORTS** -> gui.hangar_presets.obsolete.hangar_gui_config (Runtime module namespace reference)
- gui.hangar_presets.obsolete - **IMPORTS** -> gui.hangar_presets.obsolete.hangar_presets_reader (Runtime module namespace reference)