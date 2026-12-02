# fun_random.helpers.server_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/fun_random.helpers.server_settings
- **Objects:** 33
- **Updated:** 2026-12-02 10:59:53

## Objects

### fun_random.helpers.server_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/helpers/server_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "DEFAULT_ASSETS_PACK", 
    "DEFAULT_PRIORITY", 
    "DEFAULT_SETTINGS_KEY", 
    "FunMetaProgressionConfig", 
    "FunProgressionConfig", 
    "FunRandomConfig", 
    "FunSubModeClientConfig", 
    "FunSubModeConfig", 
    "FunSubModeFiltrationConfig", 
    "FunSubModeImpl", 
    "FunSubModeSeasonalityConfig", 
    "UNKNOWN_EVENT_ID", 
    "UNKNOWN_WWISE_REMAPPING", 
    "absolute_import", 
    "makeTupleByDict", 
    "namedtuple", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.helpers.server_settings.DEFAULT_ASSETS_PACK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

undefined

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.helpers.server_settings.DEFAULT_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.helpers.server_settings.DEFAULT_SETTINGS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

undefined

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.helpers.server_settings.FunMetaProgressionConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_FunMetaProgressionConfig__packProgressionsConfigs", 
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunMetaProgressionConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### fun_random.helpers.server_settings.FunMetaProgressionConfig._FunMetaProgressionConfig__packProgressionsConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunMetaProgressionConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### fun_random.helpers.server_settings.FunMetaProgressionConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunMetaProgressionConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### fun_random.helpers.server_settings.FunProgressionConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunProgressionConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### fun_random.helpers.server_settings.FunProgressionConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunProgressionConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### fun_random.helpers.server_settings.FunRandomConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunRandomConfig__filterAllowedFields", 
    "_FunRandomConfig__packMetaProgressionConfig", 
    "_FunRandomConfig__packSubModesConfigs", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunRandomConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunRandomConfig._FunRandomConfig__filterAllowedFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, allowedFields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunRandomConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunRandomConfig._FunRandomConfig__packMetaProgressionConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunRandomConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### fun_random.helpers.server_settings.FunRandomConfig._FunRandomConfig__packSubModesConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunRandomConfig"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunRandomConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunRandomConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunRandomConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunRandomConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeClientConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunSubModeClientConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeClientConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeClientConfig"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FunSubModeConfig__filterAllowedFields", 
    "_FunSubModeConfig__packConfigPart", 
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunSubModeConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeConfig._FunSubModeConfig__filterAllowedFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, allowedFields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeConfig"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeConfig._FunSubModeConfig__packConfigPart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, configPartCls, configPartName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeConfig"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeConfig"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeFiltrationConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings.FunSubModeFiltrationConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeFiltrationConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeFiltrationConfig"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DEV_TEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeSeasonalityConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FunSubModeSeasonalityConfig__packSeasonalityConfig", 
    "asDict", 
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings.FunSubModeSeasonalityConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeSeasonalityConfig._FunSubModeSeasonalityConfig__packSeasonalityConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeSeasonalityConfig"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeSeasonalityConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeSeasonalityConfig"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.FunSubModeSeasonalityConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeSeasonalityConfig"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.helpers.server_settings.UNKNOWN_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.helpers.server_settings.UNKNOWN_WWISE_REMAPPING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

unknownRemapping

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.helpers.server_settings.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.helpers.server_settings.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.helpers.server_settings.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- fun_random.helpers.server_settings.FunMetaProgressionConfig - **INHERITS** -> fun_random.helpers.server_settings._FunMetaProgressionConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunMetaProgressionConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunMetaProgressionConfig._FunMetaProgressionConfig__packProgressionsConfigs (Runtime class dictionary)
- fun_random.helpers.server_settings.FunMetaProgressionConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunMetaProgressionConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeFiltrationConfig - **INHERITS** -> fun_random.helpers.server_settings.FunSubModeFiltrationConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunSubModeFiltrationConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunSubModeFiltrationConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunRandomConfig - **INHERITS** -> fun_random.helpers.server_settings._FunRandomConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunRandomConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunRandomConfig._FunRandomConfig__packMetaProgressionConfig (Runtime class dictionary)
- fun_random.helpers.server_settings.FunRandomConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunRandomConfig.replace (Runtime class dictionary)
- fun_random.helpers.server_settings.FunRandomConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunRandomConfig._FunRandomConfig__filterAllowedFields (Runtime class dictionary)
- fun_random.helpers.server_settings.FunRandomConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunRandomConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunRandomConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunRandomConfig._FunRandomConfig__packSubModesConfigs (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeSeasonalityConfig - **INHERITS** -> fun_random.helpers.server_settings.FunSubModeSeasonalityConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunSubModeSeasonalityConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunSubModeSeasonalityConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeSeasonalityConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunSubModeSeasonalityConfig.asDict (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeSeasonalityConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunSubModeSeasonalityConfig._FunSubModeSeasonalityConfig__packSeasonalityConfig (Runtime class dictionary)
- fun_random.helpers.server_settings.FunProgressionConfig - **INHERITS** -> fun_random.helpers.server_settings._FunProgressionConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunProgressionConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunProgressionConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeImpl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.helpers.server_settings.FunSubModeClientConfig - **INHERITS** -> fun_random.helpers.server_settings._FunSubModeClientConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunSubModeClientConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunSubModeClientConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeConfig - **INHERITS** -> fun_random.helpers.server_settings._FunSubModeConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunSubModeConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunSubModeConfig._FunSubModeConfig__filterAllowedFields (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunSubModeConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeConfig - **DECLARES_METHOD** -> fun_random.helpers.server_settings.FunSubModeConfig._FunSubModeConfig__packConfigPart (Runtime class dictionary)