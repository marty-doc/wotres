# helpers.log.config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.log.config
- **Objects:** 10
- **Updated:** 2026-12-02 11:18:18

## Objects

### helpers.log.config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/log/config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BWLogging", 
    "ENV_KEY", 
    "LogConfigurator", 
    "XML_CFG_FILE", 
    "_readConfigItem", 
    "absolute_import", 
    "handlers", 
    "hooks", 
    "logging", 
    "os", 
    "readXMLConfig", 
    "resource_helper", 
    "setupFromXML", 
    "viewvalues"
  ]
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### helpers.log.config.ENV_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

PY_LOGGING_CFG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### helpers.log.config.LogConfigurator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_clearConvertor", 
    "clear"
  ], 
  "bases": [
    "logging.config.DictConfigurator"
  ]
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### helpers.log.config.LogConfigurator._clearConvertor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, convertor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.log.config.LogConfigurator"
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### helpers.log.config.LogConfigurator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.log.config.LogConfigurator"
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### helpers.log.config.XML_CFG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

logging.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### helpers.log.config._readConfigItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, ctx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### helpers.log.config.readXMLConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filename)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### helpers.log.config.setupFromXML

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (envKey=PY_LOGGING_CFG, filename=logging.xml, level=20)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### helpers.log.config.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, Resources and Configuration

## Relationships

- helpers.log.config - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.log.config - **IMPORTS** -> helpers.log.hooks (Runtime module namespace reference)
- helpers.log.config - **IMPORTS** -> helpers.log.handlers (Runtime module namespace reference)
- helpers.log.config - **IMPORTS** -> resource_helper (Runtime module namespace reference)
- helpers.log.config.LogConfigurator - **INHERITS** -> logging.config.DictConfigurator (Runtime class __bases__)
- helpers.log.config.LogConfigurator - **DECLARES_METHOD** -> helpers.log.config.LogConfigurator.clear (Runtime class dictionary)
- helpers.log.config.LogConfigurator - **DECLARES_METHOD** -> helpers.log.config.LogConfigurator._clearConvertor (Runtime class dictionary)
- helpers.log.config - **IMPORTS** -> os (Runtime module namespace reference)
- helpers.log.config - **IMPORTS** -> BWLogging (Runtime module namespace reference)