# fun_random.gui.feature.configs.providers.fun_mode_configuration

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.configs.providers.fun_mode_configuration
- **Objects:** 11
- **Updated:** 2026-12-02 10:59:23

## Objects

### fun_random.gui.feature.configs.providers.fun_mode_configuration

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/configs/providers/fun_mode_configuration.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FunBaseConfigurationProvider", 
    "FunModeConfigurationProvider", 
    "absolute_import", 
    "collectModeAssetsPackConfigPath", 
    "deepMergeDicts", 
    "funModeCompositeConfigurationSchema", 
    "typing"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_CONFIGURATION_SCHEMA", 
    "_EMPTY_CONFIGURATION_PATH", 
    "_getRuntimeConfiguration", 
    "getConfigurationByPath", 
    "getConfigurationModel", 
    "initConfigurationsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider._getRuntimeConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider.getConfigurationByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, User Interface

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider.initConfigurationsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider._getRuntimeConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.fun_mode_configuration.collectModeAssetsPackConfigPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (assetsPointer)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, User Interface

### fun_random.gui.feature.configs.providers.fun_mode_configuration.deepMergeDicts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (destination, source)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

## Relationships

- fun_random.gui.feature.configs.providers.fun_mode_configuration - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider - **INHERITS** -> fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider (Runtime class __bases__)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider.getConfigurationByPath (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider.initConfigurationsCache (Runtime class dictionary)