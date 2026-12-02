# account_helpers.settings_core

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.settings_core
- **Objects:** 50
- **Updated:** 2026-12-02 10:57:15

## Objects

### account_helpers.settings_core

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/settings_core/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "IBattleCommunicationsSettings", 
    "ISettingsCache", 
    "ISettingsCore", 
    "IntUserSettings", 
    "InterfaceScaleManager", 
    "ServerSettingsManager", 
    "SettingsCache", 
    "SettingsCore", 
    "absolute_import", 
    "battle_communications_settings", 
    "getSettingsCoreConfig", 
    "longToInt32", 
    "migrations", 
    "options", 
    "settings_constants", 
    "settings_storages"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.IBattleCommunicationsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.IBattleCommunicationsSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.IBattleCommunicationsSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.IBattleCommunicationsSettings.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.IBattleCommunicationsSettings.showBaseMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.IBattleCommunicationsSettings.showCalloutMessages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.IBattleCommunicationsSettings.showInPlayerList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.IBattleCommunicationsSettings.showLocationMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.IBattleCommunicationsSettings.showStickyMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD, Resources and Configuration, Social Features and Communication

### account_helpers.settings_core.ISettingsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.delSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.getVersion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.setVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.getSettingsCoreConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.longToInt32

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

## Relationships

- account_helpers.settings_core - **IMPORTS** -> account_helpers.settings_core.SettingsCache (Runtime module namespace reference)
- account_helpers.settings_core - **IMPORTS** -> account_helpers.settings_core.settings_storages (Runtime module namespace reference)
- account_helpers.settings_core - **IMPORTS** -> account_helpers.settings_core.ServerSettingsManager (Runtime module namespace reference)
- account_helpers.settings_core - **IMPORTS** -> account_helpers.settings_core.SettingsCore (Runtime module namespace reference)
- account_helpers.settings_core - **IMPORTS** -> account_helpers.settings_core.InterfaceScaleManager (Runtime module namespace reference)
- account_helpers.settings_core - **IMPORTS** -> account_helpers.settings_core.battle_communications_settings (Runtime module namespace reference)
- account_helpers.settings_core - **IMPORTS** -> account_helpers.settings_core.migrations (Runtime module namespace reference)
- account_helpers.settings_core.IBattleCommunicationsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- account_helpers.settings_core.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- account_helpers.settings_core.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- account_helpers.settings_core.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- account_helpers.settings_core.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- account_helpers.settings_core.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- account_helpers.settings_core.IBattleCommunicationsSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- account_helpers.settings_core.IBattleCommunicationsSettings - **DECLARES_METHOD** -> account_helpers.settings_core.IBattleCommunicationsSettings.init (Runtime class dictionary)
- account_helpers.settings_core.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> account_helpers.settings_core.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- account_helpers.settings_core.ISettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCache.setSettings (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCache.update (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCache.fini (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCache.getVersion (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCache.setVersion (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCache - **DECLARES_PROPERTY** -> account_helpers.settings_core.ISettingsCache.waitForSync (Runtime property descriptor)
- account_helpers.settings_core.ISettingsCache - **DECLARES_PROPERTY** -> account_helpers.settings_core.ISettingsCache.settings (Runtime property descriptor)
- account_helpers.settings_core.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCache.clear (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCache.setSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCache.getSetting (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCache.isSynced (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCache.getSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCache.init (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCache.delSettings (Runtime class dictionary)
- account_helpers.settings_core - **IMPORTS** -> account_helpers.settings_core.options (Runtime module namespace reference)
- account_helpers.settings_core - **IMPORTS** -> account_helpers.settings_core.IntUserSettings (Runtime module namespace reference)
- account_helpers.settings_core.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.clearStorages (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.ISettingsCore.isReady (Runtime property descriptor)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.revertSettings (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.applySetting (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.fini (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.applyStorages (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.ISettingsCore.interfaceScale (Runtime property descriptor)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.packSettings (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.isSettingChanged (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.clear (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.ISettingsCore.serverSettings (Runtime property descriptor)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.init (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.previewSetting (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.getSetting (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.getApplyMethod (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.ISettingsCore.storages (Runtime property descriptor)
- account_helpers.settings_core.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.ISettingsCore.options (Runtime property descriptor)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.applySettings (Runtime class dictionary)
- account_helpers.settings_core.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.ISettingsCore.confirmChanges (Runtime class dictionary)
- account_helpers.settings_core - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)