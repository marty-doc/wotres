# messenger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger
- **Objects:** 14
- **Updated:** 2026-12-02 11:21:43

## Objects

### messenger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "MessengerEntry", 
    "MessengerSettings", 
    "SoftException", 
    "absolute_import", 
    "doc_loaders", 
    "error", 
    "ext", 
    "formatters", 
    "g_settings", 
    "gui", 
    "inject", 
    "m_constants", 
    "m_settings", 
    "normalizeGroupId", 
    "proto", 
    "storage", 
    "typing", 
    "unicode_from_utf8"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_MessengerSettings__accs_onSettingsChanged", 
    "_MessengerSettings__colorsSchemes", 
    "_MessengerSettings__defaultUserPrefsSnapshot", 
    "_MessengerSettings__eManager", 
    "_MessengerSettings__isUserPrefsInited", 
    "_MessengerSettings__messageFormatters", 
    "battle", 
    "fini", 
    "getColorScheme", 
    "htmlTemplates", 
    "init", 
    "lobby", 
    "msgTemplates", 
    "onColorsSchemesUpdated", 
    "onUserPreferencesUpdated", 
    "resetBattleReceiverIfNeed", 
    "resetUserPreferences", 
    "saveUserPreferences", 
    "server", 
    "settingsCore", 
    "update", 
    "userPrefs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.MessengerSettings._MessengerSettings__accs_onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.MessengerSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.MessengerSettings.getColorScheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.MessengerSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.MessengerSettings.resetBattleReceiverIfNeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.MessengerSettings.resetUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.MessengerSettings.saveUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.MessengerSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.SoftException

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

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.error

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.normalizeGroupId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.unicode_from_utf8

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Social Features and Communication

## Relationships

- messenger - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- messenger - **IMPORTS** -> messenger.m_constants (Runtime module namespace reference)
- messenger - **IMPORTS** -> messenger.formatters (Runtime module namespace reference)
- messenger - **IMPORTS** -> messenger.proto (Runtime module namespace reference)
- messenger - **IMPORTS** -> messenger.doc_loaders (Runtime module namespace reference)
- messenger - **IMPORTS** -> messenger.storage (Runtime module namespace reference)
- messenger.error - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- messenger - **IMPORTS** -> messenger.m_settings (Runtime module namespace reference)
- messenger - **IMPORTS** -> messenger.ext (Runtime module namespace reference)
- messenger - **IMPORTS** -> messenger.gui (Runtime module namespace reference)
- messenger - **IMPORTS** -> typing (Runtime module namespace reference)
- messenger - **IMPORTS** -> messenger.inject (Runtime module namespace reference)
- messenger.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- messenger.MessengerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.MessengerSettings - **DECLARES_METHOD** -> messenger.MessengerSettings._MessengerSettings__accs_onSettingsChanged (Runtime class dictionary)
- messenger.MessengerSettings - **DECLARES_METHOD** -> messenger.MessengerSettings.resetBattleReceiverIfNeed (Runtime class dictionary)
- messenger.MessengerSettings - **DECLARES_METHOD** -> messenger.MessengerSettings.update (Runtime class dictionary)
- messenger.MessengerSettings - **DECLARES_METHOD** -> messenger.MessengerSettings.fini (Runtime class dictionary)
- messenger.MessengerSettings - **DECLARES_METHOD** -> messenger.MessengerSettings.saveUserPreferences (Runtime class dictionary)
- messenger.MessengerSettings - **DECLARES_METHOD** -> messenger.MessengerSettings.getColorScheme (Runtime class dictionary)
- messenger.MessengerSettings - **DECLARES_METHOD** -> messenger.MessengerSettings.init (Runtime class dictionary)
- messenger.MessengerSettings - **DECLARES_METHOD** -> messenger.MessengerSettings.resetUserPreferences (Runtime class dictionary)