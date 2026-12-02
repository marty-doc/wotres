# last_stand.gui.hangar_presets.ls_presets_reader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.hangar_presets.ls_presets_reader
- **Objects:** 13
- **Updated:** 2026-12-02 11:20:36

## Objects

### last_stand.gui.hangar_presets.ls_presets_reader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/hangar_presets/ls_presets_reader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DefaultPresetReader", 
    "LSPresetsReader", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader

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

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config, presetName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, configPath, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (baseComponents, override)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, presetName, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._updateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, items, queueType, preset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader.isDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader.readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### last_stand.gui.hangar_presets.ls_presets_reader.LSPresetsReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_CONFIG_PATH", 
    "isDefault"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### last_stand.gui.hangar_presets.ls_presets_reader.LSPresetsReader.isDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.LSPresetsReader"
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._updateItems (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._getPreset (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader.readConfig (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader.isDefault (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.LSPresetsReader - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_presets_reader.LSPresetsReader - **DECLARES_METHOD** -> last_stand.gui.hangar_presets.ls_presets_reader.LSPresetsReader.isDefault (Runtime class dictionary)