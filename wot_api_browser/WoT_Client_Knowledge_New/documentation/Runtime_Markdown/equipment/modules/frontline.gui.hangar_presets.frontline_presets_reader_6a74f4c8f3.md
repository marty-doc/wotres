# frontline.gui.hangar_presets.frontline_presets_reader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.hangar_presets.frontline_presets_reader
- **Objects:** 13
- **Updated:** 2026-12-02 10:59:08

## Objects

### frontline.gui.hangar_presets.frontline_presets_reader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/hangar_presets/frontline_presets_reader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DefaultPresetReader", 
    "FrontlinePresetsReader", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader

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

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config, presetName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, configPath, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (baseComponents, override)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, presetName, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._updateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, items, queueType, preset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader.isDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader.readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### frontline.gui.hangar_presets.frontline_presets_reader.FrontlinePresetsReader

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

### frontline.gui.hangar_presets.frontline_presets_reader.FrontlinePresetsReader.isDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.FrontlinePresetsReader"
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._updateItems (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._getPreset (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader.readConfig (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader.isDefault (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.FrontlinePresetsReader - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_presets_reader.FrontlinePresetsReader - **DECLARES_METHOD** -> frontline.gui.hangar_presets.frontline_presets_reader.FrontlinePresetsReader.isDefault (Runtime class dictionary)