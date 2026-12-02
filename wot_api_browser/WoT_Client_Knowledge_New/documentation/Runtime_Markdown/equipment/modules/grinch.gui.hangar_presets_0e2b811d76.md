# grinch.gui.hangar_presets

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.gui.hangar_presets
- **Objects:** 8
- **Updated:** 2026-12-02 11:00:25

## Objects

### grinch.gui.hangar_presets

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/hangar_presets/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "GrinchPresetsGetter", 
    "GrinchPresetsReader", 
    "QUEUE_TYPE", 
    "absolute_import", 
    "grinch_hangar_presets_getter", 
    "grinch_hangar_presets_reader", 
    "registerGrinchHangarPresets", 
    "registerHangarDynamicGuiProvider", 
    "registerHangarPresetsReader"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### grinch.gui.hangar_presets.GrinchPresetsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_QUEUE_TYPE"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### grinch.gui.hangar_presets.GrinchPresetsGetter._LOBBY_HEADER_HELPER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.hangar_presets.GrinchPresetsGetter"
}

**Additional Topics:** User Interface, Hangar and Garage

### grinch.gui.hangar_presets.GrinchPresetsReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_CONFIG_PATH"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### grinch.gui.hangar_presets.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### grinch.gui.hangar_presets.registerGrinchHangarPresets

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### grinch.gui.hangar_presets.registerHangarDynamicGuiProvider

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, processor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### grinch.gui.hangar_presets.registerHangarPresetsReader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reader)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- grinch.gui.hangar_presets - **IMPORTS** -> grinch.gui.hangar_presets.grinch_hangar_presets_getter (Runtime module namespace reference)
- grinch.gui.hangar_presets - **IMPORTS** -> grinch.gui.hangar_presets.grinch_hangar_presets_reader (Runtime module namespace reference)
- grinch.gui.hangar_presets.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- grinch.gui.hangar_presets.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.hangar_presets.GrinchPresetsReader - **INHERITS** -> gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader (Runtime class __bases__)
- grinch.gui.hangar_presets.GrinchPresetsGetter - **INHERITS** -> gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- grinch.gui.hangar_presets.GrinchPresetsGetter - **DECLARES_METHOD** -> grinch.gui.hangar_presets.GrinchPresetsGetter._LOBBY_HEADER_HELPER (Runtime class dictionary)