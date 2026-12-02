# web.web_client_api.request.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.request.settings
- **Objects:** 19
- **Updated:** 2026-12-02 11:23:43

## Objects

### web.web_client_api.request.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/request/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ILimitedUIController", 
    "LUI_RULES", 
    "SettingsWebApiMixin", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "helpers", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### web.web_client_api.request.settings.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.request.settings.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### web.web_client_api.request.settings.SettingsWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MODE_HIDE_COUNTERS", 
    "_SettingsWebApiMixin__limitedUIController", 
    "getSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### web.web_client_api.request.settings.SettingsWebApiMixin.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.request.settings.SettingsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### web.web_client_api.request.settings.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### web.web_client_api.request.settings.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

## Relationships

- web.web_client_api.request.settings.SettingsWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.settings.SettingsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.request.settings.SettingsWebApiMixin.getSettings (Runtime class dictionary)
- web.web_client_api.request.settings.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.request.settings.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_PROPERTY** -> web.web_client_api.request.settings.ILimitedUIController.isInited (Runtime property descriptor)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_METHOD** -> web.web_client_api.request.settings.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_METHOD** -> web.web_client_api.request.settings.ILimitedUIController.stopObserves (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_METHOD** -> web.web_client_api.request.settings.ILimitedUIController.completeRule (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_METHOD** -> web.web_client_api.request.settings.ILimitedUIController.completeAllRules (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_METHOD** -> web.web_client_api.request.settings.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_PROPERTY** -> web.web_client_api.request.settings.ILimitedUIController.isEnabled (Runtime property descriptor)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_METHOD** -> web.web_client_api.request.settings.ILimitedUIController.startObserves (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_PROPERTY** -> web.web_client_api.request.settings.ILimitedUIController.version (Runtime property descriptor)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_METHOD** -> web.web_client_api.request.settings.ILimitedUIController.stopObserve (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_PROPERTY** -> web.web_client_api.request.settings.ILimitedUIController.configVersion (Runtime property descriptor)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_METHOD** -> web.web_client_api.request.settings.ILimitedUIController.startObserve (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController - **DECLARES_PROPERTY** -> web.web_client_api.request.settings.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- web.web_client_api.request.settings - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.request.settings - **IMPORTS** -> helpers (Runtime module namespace reference)