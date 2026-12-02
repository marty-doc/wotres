# account_helpers.settings_core.IntUserSettings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.settings_core.IntUserSettings
- **Objects:** 18
- **Updated:** 2026-12-02 10:57:15

## Objects

### account_helpers.settings_core.IntUserSettings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/settings_core/IntUserSettings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountCommands", 
    "IntUserSettings", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "absolute_import", 
    "longToInt32", 
    "partial", 
    "viewitems"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.IntUserSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_IntUserSettings__onGetCacheResponse", 
    "_IntUserSettings__onGetResponse", 
    "addIntSettings", 
    "delIntSettings", 
    "get", 
    "getCache", 
    "isSynchronized", 
    "onProxyBecomeNonPlayer", 
    "onProxyBecomePlayer", 
    "setProxy", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.IntUserSettings._IntUserSettings__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.IntUserSettings._IntUserSettings__onGetResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statName, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.IntUserSettings.addIntSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.IntUserSettings.delIntSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.IntUserSettings.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.IntUserSettings.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.IntUserSettings.isSynchronized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.IntUserSettings.onProxyBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.IntUserSettings.onProxyBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.IntUserSettings.setProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, syncData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.IntUserSettings.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.longToInt32

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IntUserSettings.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- account_helpers.settings_core.IntUserSettings.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.IntUserSettings - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.settings_core.IntUserSettings.IntUserSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.IntUserSettings.IntUserSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IntUserSettings.IntUserSettings.addIntSettings (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IntUserSettings.IntUserSettings.onProxyBecomePlayer (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IntUserSettings.IntUserSettings.get (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IntUserSettings.IntUserSettings.isSynchronized (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IntUserSettings.IntUserSettings.onProxyBecomeNonPlayer (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IntUserSettings.IntUserSettings._IntUserSettings__onGetResponse (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IntUserSettings.IntUserSettings.synchronize (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IntUserSettings.IntUserSettings._IntUserSettings__onGetCacheResponse (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IntUserSettings.IntUserSettings.delIntSettings (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IntUserSettings.IntUserSettings.setProxy (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IntUserSettings.IntUserSettings.getCache (Runtime class dictionary)