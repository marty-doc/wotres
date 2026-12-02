# story_mode.gui.impl.battle.lore_settings_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/story_mode.gui.impl.battle.lore_settings_model
- **Objects:** 9
- **Updated:** 2026-12-02 11:22:54

## Objects

### story_mode.gui.impl.battle.lore_settings_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/battle/lore_settings_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "EpilogueLoreModel", 
    "GameParamsScopeFlags", 
    "LoreSettingsModel", 
    "MissionLoreModel", 
    "ResMgr", 
    "_LORE_SETTINGS_PATH", 
    "absolute_import", 
    "epilogueLoreSchema", 
    "fields", 
    "getLoreSettings", 
    "loreSchema", 
    "missionLoreSchema", 
    "models", 
    "schemas", 
    "section2dict", 
    "soundSchema", 
    "typing", 
    "validate"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.impl.battle.lore_settings_model.EpilogueLoreModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "music", 
    "vo"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.impl.battle.lore_settings_model.GameParamsScopeFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BASE", 
    "CELL_ARENA", 
    "CLIENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.impl.battle.lore_settings_model.GameParamsScopeFlags._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.lore_settings_model.GameParamsScopeFlags"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.impl.battle.lore_settings_model.LoreSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "epilogue", 
    "mission"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.impl.battle.lore_settings_model.MissionLoreModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "battleMusic", 
    "id", 
    "music", 
    "vo"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.battle.lore_settings_model._LORE_SETTINGS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/gui/lore.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, User Interface

### story_mode.gui.impl.battle.lore_settings_model.getLoreSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.impl.battle.lore_settings_model.soundSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "story_mode_common.configs.sounds_schema.SoundSchema"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.impl.battle.lore_settings_model - **EXPOSES_RUNTIME_INSTANCE** -> story_mode_common.configs.sounds_schema.SoundSchema (Instance found in module global namespace)
- story_mode.gui.impl.battle.lore_settings_model.GameParamsScopeFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode.gui.impl.battle.lore_settings_model.GameParamsScopeFlags - **DECLARES_METHOD** -> story_mode.gui.impl.battle.lore_settings_model.GameParamsScopeFlags._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.battle.lore_settings_model.LoreSettingsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.impl.battle.lore_settings_model - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- story_mode.gui.impl.battle.lore_settings_model - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- story_mode.gui.impl.battle.lore_settings_model - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.impl.battle.lore_settings_model.MissionLoreModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.impl.battle.lore_settings_model - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- story_mode.gui.impl.battle.lore_settings_model.EpilogueLoreModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.impl.battle.lore_settings_model - **IMPORTS** -> section2dict (Runtime module namespace reference)
- story_mode.gui.impl.battle.lore_settings_model - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- story_mode.gui.impl.battle.lore_settings_model - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)