# fun_random.gui.feature.configs.providers.base_configuration

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.feature.configs.providers.base_configuration
- **Objects:** 8
- **Updated:** 2026-12-02 10:59:23

## Objects

### fun_random.gui.feature.configs.providers.base_configuration

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/configs/providers/base_configuration.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FunBaseConfigurationProvider", 
    "ResMgr", 
    "SoftException", 
    "absolute_import", 
    "copy", 
    "deepMergeDicts", 
    "g_configurationsCache", 
    "schemas", 
    "section2dict", 
    "typing"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider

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

**Additional Topics:** Resources and Configuration, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider._getRuntimeConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider.getConfigurationByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, File System and Packages, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider.initConfigurationsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.providers.base_configuration.SoftException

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

**Additional Topics:** Resources and Configuration, User Interface, Logging and Diagnostics, XML and Game Configuration

### fun_random.gui.feature.configs.providers.base_configuration.deepMergeDicts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (destination, source)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface, XML and Game Configuration

## Relationships

- fun_random.gui.feature.configs.providers.base_configuration - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider.getConfigurationByPath (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider.initConfigurationsCache (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.base_configuration - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.configs.providers.base_configuration - **IMPORTS** -> section2dict (Runtime module namespace reference)
- fun_random.gui.feature.configs.providers.base_configuration - **IMPORTS** -> copy (Runtime module namespace reference)
- fun_random.gui.feature.configs.providers.base_configuration.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- fun_random.gui.feature.configs.providers.base_configuration - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)