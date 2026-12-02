# story_mode.configs.sm_client_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.configs.sm_client_settings
- **Objects:** 16
- **Updated:** 2026-12-02 11:22:51

## Objects

### story_mode.configs.sm_client_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/configs/sm_client_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BattlesCountSelectorModel", 
    "ClientSettingsModel", 
    "EXTENSION_NAME", 
    "EventMissionSelector", 
    "EventModel", 
    "MissionSelectorsModel", 
    "MissionsDifficulty", 
    "ResMgr", 
    "SoftException", 
    "_CLIENT_SETTINGS_PATH", 
    "_g_clientSettings", 
    "_validateMissionSelectors", 
    "absolute_import", 
    "battlesCountSelectorSchema", 
    "clientSettingsSchema", 
    "eventSchema", 
    "exceptions", 
    "fields", 
    "getClientSettings", 
    "initialize", 
    "missionSelectorsSchema", 
    "models", 
    "os", 
    "schemas", 
    "section2dict", 
    "typing", 
    "validate"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### story_mode.configs.sm_client_settings.BattlesCountSelectorModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDifficulty", 
    "hard", 
    "normal"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode.configs.sm_client_settings.BattlesCountSelectorModel.getDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.configs.sm_client_settings.BattlesCountSelectorModel"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode.configs.sm_client_settings.ClientSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "event"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### story_mode.configs.sm_client_settings.EXTENSION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### story_mode.configs.sm_client_settings.EventMissionSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLES_COUNT", 
    "DEFAULT", 
    "WITH_UNLOCK_MISSION", 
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

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, Events and Handlers

### story_mode.configs.sm_client_settings.EventMissionSelector._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.configs.sm_client_settings.EventMissionSelector"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, Events and Handlers

### story_mode.configs.sm_client_settings.EventModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "missionSelectors"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, Events and Handlers

### story_mode.configs.sm_client_settings.MissionSelectorsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "active", 
    "battlesCount", 
    "default", 
    "withUnlockMission"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### story_mode.configs.sm_client_settings.MissionsDifficulty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "HARD", 
    "NORMAL", 
    "UNDEFINED", 
    "VERY_HARD", 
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

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### story_mode.configs.sm_client_settings.MissionsDifficulty._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.configs.sm_client_settings.MissionsDifficulty"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### story_mode.configs.sm_client_settings.SoftException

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

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### story_mode.configs.sm_client_settings._CLIENT_SETTINGS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode\gui/sm_client_settings.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, File System and Packages

### story_mode.configs.sm_client_settings._validateMissionSelectors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (selectorsModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### story_mode.configs.sm_client_settings.getClientSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### story_mode.configs.sm_client_settings.initialize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

## Relationships

- story_mode.configs.sm_client_settings - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- story_mode.configs.sm_client_settings.BattlesCountSelectorModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode.configs.sm_client_settings.BattlesCountSelectorModel - **DECLARES_METHOD** -> story_mode.configs.sm_client_settings.BattlesCountSelectorModel.getDifficulty (Runtime class dictionary)
- story_mode.configs.sm_client_settings.MissionSelectorsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode.configs.sm_client_settings - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- story_mode.configs.sm_client_settings.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- story_mode.configs.sm_client_settings - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)
- story_mode.configs.sm_client_settings.MissionsDifficulty - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.configs.sm_client_settings.MissionsDifficulty - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.configs.sm_client_settings.MissionsDifficulty - **DECLARES_METHOD** -> story_mode.configs.sm_client_settings.MissionsDifficulty._member_type_ (Runtime class dictionary)
- story_mode.configs.sm_client_settings.ClientSettingsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode.configs.sm_client_settings - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- story_mode.configs.sm_client_settings - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- story_mode.configs.sm_client_settings.EventMissionSelector - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.configs.sm_client_settings.EventMissionSelector - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.configs.sm_client_settings.EventMissionSelector - **DECLARES_METHOD** -> story_mode.configs.sm_client_settings.EventMissionSelector._member_type_ (Runtime class dictionary)
- story_mode.configs.sm_client_settings - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.configs.sm_client_settings - **IMPORTS** -> dict2model.exceptions (Runtime module namespace reference)
- story_mode.configs.sm_client_settings - **IMPORTS** -> section2dict (Runtime module namespace reference)
- story_mode.configs.sm_client_settings - **IMPORTS** -> os (Runtime module namespace reference)
- story_mode.configs.sm_client_settings.EventModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)