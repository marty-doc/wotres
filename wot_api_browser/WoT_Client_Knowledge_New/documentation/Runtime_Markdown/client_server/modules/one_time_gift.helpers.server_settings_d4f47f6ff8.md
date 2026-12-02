# one_time_gift.helpers.server_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/one_time_gift.helpers.server_settings
- **Objects:** 6
- **Updated:** 2026-12-02 11:22:16

## Objects

### one_time_gift.helpers.server_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/helpers/server_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "OneTimeGiftConfig", 
    "absolute_import", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### one_time_gift.helpers.server_settings.OneTimeGiftConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "one_time_gift.helpers.server_settings.OneTimeGiftConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### one_time_gift.helpers.server_settings.OneTimeGiftConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.helpers.server_settings.OneTimeGiftConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### one_time_gift.helpers.server_settings.OneTimeGiftConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.helpers.server_settings.OneTimeGiftConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### one_time_gift.helpers.server_settings.OneTimeGiftConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.helpers.server_settings.OneTimeGiftConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### one_time_gift.helpers.server_settings.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- one_time_gift.helpers.server_settings.OneTimeGiftConfig - **INHERITS** -> one_time_gift.helpers.server_settings.OneTimeGiftConfig (Runtime class __bases__)
- one_time_gift.helpers.server_settings.OneTimeGiftConfig - **DECLARES_METHOD** -> one_time_gift.helpers.server_settings.OneTimeGiftConfig.asDict (Runtime class dictionary)
- one_time_gift.helpers.server_settings.OneTimeGiftConfig - **DECLARES_METHOD** -> one_time_gift.helpers.server_settings.OneTimeGiftConfig.defaults (Runtime class dictionary)
- one_time_gift.helpers.server_settings.OneTimeGiftConfig - **DECLARES_METHOD** -> one_time_gift.helpers.server_settings.OneTimeGiftConfig.replace (Runtime class dictionary)