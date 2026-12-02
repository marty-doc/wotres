# helpers.log.adapters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/helpers.log.adapters
- **Objects:** 11
- **Updated:** 2026-12-02 11:18:18

## Objects

### helpers.log.adapters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/log/adapters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "InstanceContextLoggerAdapter", 
    "LoggerAdapter", 
    "absolute_import", 
    "getWithContext", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.log.adapters.InstanceContextLoggerAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "process"
  ], 
  "bases": [
    "helpers.log.adapters.LoggerAdapter"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.log.adapters.InstanceContextLoggerAdapter.process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.log.adapters.InstanceContextLoggerAdapter"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### helpers.log.adapters.LoggerAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "critical", 
    "debug", 
    "error", 
    "info", 
    "log", 
    "warning"
  ], 
  "bases": [
    "logging.LoggerAdapter"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.log.adapters.LoggerAdapter.critical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.log.adapters.LoggerAdapter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### helpers.log.adapters.LoggerAdapter.debug

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.log.adapters.LoggerAdapter"
}

### helpers.log.adapters.LoggerAdapter.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.log.adapters.LoggerAdapter"
}

**Additional Topics:** Equipment and Consumables

### helpers.log.adapters.LoggerAdapter.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.log.adapters.LoggerAdapter"
}

**Additional Topics:** Equipment and Consumables

### helpers.log.adapters.LoggerAdapter.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.log.adapters.LoggerAdapter"
}

**Additional Topics:** Equipment and Consumables

### helpers.log.adapters.LoggerAdapter.warning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.log.adapters.LoggerAdapter"
}

### helpers.log.adapters.getWithContext

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

## Relationships

- helpers.log.adapters.LoggerAdapter - **INHERITS** -> logging.LoggerAdapter (Runtime class __bases__)
- helpers.log.adapters.LoggerAdapter - **DECLARES_METHOD** -> helpers.log.adapters.LoggerAdapter.info (Runtime class dictionary)
- helpers.log.adapters.LoggerAdapter - **DECLARES_METHOD** -> helpers.log.adapters.LoggerAdapter.warning (Runtime class dictionary)
- helpers.log.adapters.LoggerAdapter - **DECLARES_METHOD** -> helpers.log.adapters.LoggerAdapter.log (Runtime class dictionary)
- helpers.log.adapters.LoggerAdapter - **DECLARES_METHOD** -> helpers.log.adapters.LoggerAdapter.error (Runtime class dictionary)
- helpers.log.adapters.LoggerAdapter - **DECLARES_METHOD** -> helpers.log.adapters.LoggerAdapter.debug (Runtime class dictionary)
- helpers.log.adapters.LoggerAdapter - **DECLARES_METHOD** -> helpers.log.adapters.LoggerAdapter.critical (Runtime class dictionary)
- helpers.log.adapters - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.log.adapters.InstanceContextLoggerAdapter - **INHERITS** -> helpers.log.adapters.LoggerAdapter (Runtime class __bases__)
- helpers.log.adapters.InstanceContextLoggerAdapter - **DECLARES_METHOD** -> helpers.log.adapters.InstanceContextLoggerAdapter.process (Runtime class dictionary)