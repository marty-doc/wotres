# fun_random.gui.feature.configs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.feature.configs
- **Objects:** 8
- **Updated:** 2026-12-02 10:59:23

## Objects

### fun_random.gui.feature.configs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/configs/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FunModeConfigurationProvider", 
    "FunSubModeConfigurationProvider", 
    "absolute_import", 
    "common", 
    "initConfigurationsCache", 
    "modes", 
    "providers", 
    "sub_modes"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### fun_random.gui.feature.configs.FunModeConfigurationProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CONFIGURATION_SCHEMA", 
    "_EMPTY_CONFIGURATION_PATH", 
    "_UNDEFINED_ASSETS_PACK_PATH", 
    "_getRuntimeConfiguration", 
    "getConfigurationModel"
  ], 
  "bases": [
    "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.FunModeConfigurationProvider._getRuntimeConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.FunModeConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.FunModeConfigurationProvider.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.FunModeConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.FunSubModeConfigurationProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_CONFIGURATION_SCHEMA", 
    "_EMPTY_CONFIGURATION_PATH", 
    "_getRuntimeConfiguration", 
    "getConfigurationModel"
  ], 
  "bases": [
    "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.FunSubModeConfigurationProvider._getRuntimeConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subMode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.FunSubModeConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.FunSubModeConfigurationProvider.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.FunSubModeConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.initConfigurationsCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface, XML and Game Configuration

## Relationships

- fun_random.gui.feature.configs - **IMPORTS** -> fun_random.gui.feature.configs.modes (Runtime module namespace reference)
- fun_random.gui.feature.configs - **IMPORTS** -> fun_random.gui.feature.configs.providers (Runtime module namespace reference)
- fun_random.gui.feature.configs.FunSubModeConfigurationProvider - **INHERITS** -> fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider (Runtime class __bases__)
- fun_random.gui.feature.configs.FunSubModeConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.FunSubModeConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.configs.FunSubModeConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.FunSubModeConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.configs - **IMPORTS** -> fun_random.gui.feature.configs.common (Runtime module namespace reference)
- fun_random.gui.feature.configs.FunModeConfigurationProvider - **INHERITS** -> fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider (Runtime class __bases__)
- fun_random.gui.feature.configs.FunModeConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.FunModeConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.configs.FunModeConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.FunModeConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.configs - **IMPORTS** -> fun_random.gui.feature.configs.sub_modes (Runtime module namespace reference)