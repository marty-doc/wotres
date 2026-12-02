# hints.battle.schemas.newbie

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/hints.battle.schemas.newbie
- **Objects:** 33
- **Updated:** 2026-12-02 11:18:24

## Objects

### hints.battle.schemas.newbie

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/hints/battle/schemas/newbie.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "CHMLifecycleType", 
    "CHMSoundType", 
    "CHMTextType", 
    "CHMVisualType", 
    "ClientHintHistoryModel", 
    "ClientHintHistorySchema", 
    "ClientHintModel", 
    "ClientHintSchema", 
    "HMCContextType", 
    "HMCPropsType", 
    "INewbieBattleHintsController", 
    "NewbieClientHintHistoryModel", 
    "NewbieClientHintHistorySchema", 
    "NewbieClientHintModel", 
    "_DEFAULT_DISPLAY_COUNT", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "fields", 
    "getLogger", 
    "hintSchema", 
    "typing", 
    "validate"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.newbie.CHMLifecycleType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.newbie.CHMSoundType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### hints.battle.schemas.newbie.CHMTextType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### hints.battle.schemas.newbie.CHMVisualType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.newbie.ClientHintHistoryModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_reprArgs", 
    "cooldown", 
    "modifyPriority", 
    "perBattleCount", 
    "totalDisplayCount"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.ClientHintHistoryModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.ClientHintHistoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.ClientHintHistorySchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.ClientHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createVO", 
    "_formatMessage", 
    "_reprArgs", 
    "_sessionProvider", 
    "canBeShown", 
    "createVO", 
    "history", 
    "lifecycle", 
    "sound", 
    "text", 
    "validate", 
    "visual"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintModel", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.ClientHintModel._createVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.ClientHintModel._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.ClientHintModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.ClientHintModel.canBeShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.ClientHintModel.createVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.ClientHintModel.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Security and Validation

### hints.battle.schemas.newbie.ClientHintSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "historySchema", 
    "soundSchema", 
    "textSchema", 
    "visualSchema"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.HMCContextType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### hints.battle.schemas.newbie.HMCPropsType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.newbie.INewbieBattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "getDisplayCount", 
    "isEnabled", 
    "isUserSettingEnabled", 
    "resetHistory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### hints.battle.schemas.newbie.INewbieBattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### hints.battle.schemas.newbie.INewbieBattleHintsController.getDisplayCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### hints.battle.schemas.newbie.INewbieBattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### hints.battle.schemas.newbie.INewbieBattleHintsController.isUserSettingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### hints.battle.schemas.newbie.INewbieBattleHintsController.resetHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### hints.battle.schemas.newbie.NewbieClientHintHistoryModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_reprArgs", 
    "displayCount"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintHistoryModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.NewbieClientHintHistoryModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.NewbieClientHintHistoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.NewbieClientHintHistorySchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintHistorySchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.NewbieClientHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newbieHintsCtrl", 
    "canBeShown", 
    "validate"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.NewbieClientHintModel.canBeShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.NewbieClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.newbie.NewbieClientHintModel.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.newbie.NewbieClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Security and Validation

### hints.battle.schemas.newbie._DEFAULT_DISPLAY_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.newbie._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### hints.battle.schemas.newbie.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- hints.battle.schemas.newbie.NewbieClientHintHistoryModel - **INHERITS** -> hints.battle.schemas.base.ClientHintHistoryModel (Runtime class __bases__)
- hints.battle.schemas.newbie.NewbieClientHintHistoryModel - **DECLARES_METHOD** -> hints.battle.schemas.newbie.NewbieClientHintHistoryModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.newbie.NewbieClientHintHistorySchema - **INHERITS** -> hints.battle.schemas.base.ClientHintHistorySchema (Runtime class __bases__)
- hints.battle.schemas.newbie.ClientHintModel - **INHERITS** -> hints_common.battle.schemas.base.CommonHintModel (Runtime class __bases__)
- hints.battle.schemas.newbie.ClientHintModel - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- hints.battle.schemas.newbie.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.newbie.ClientHintModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.newbie.ClientHintModel._createVO (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.newbie.ClientHintModel.createVO (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.newbie.ClientHintModel._formatMessage (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.newbie.ClientHintModel.canBeShown (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.newbie.ClientHintModel.validate (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintHistorySchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.newbie - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- hints.battle.schemas.newbie.INewbieBattleHintsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hints.battle.schemas.newbie.INewbieBattleHintsController - **DECLARES_METHOD** -> hints.battle.schemas.newbie.INewbieBattleHintsController.fini (Runtime class dictionary)
- hints.battle.schemas.newbie.INewbieBattleHintsController - **DECLARES_METHOD** -> hints.battle.schemas.newbie.INewbieBattleHintsController.resetHistory (Runtime class dictionary)
- hints.battle.schemas.newbie.INewbieBattleHintsController - **DECLARES_METHOD** -> hints.battle.schemas.newbie.INewbieBattleHintsController.isEnabled (Runtime class dictionary)
- hints.battle.schemas.newbie.INewbieBattleHintsController - **DECLARES_METHOD** -> hints.battle.schemas.newbie.INewbieBattleHintsController.getDisplayCount (Runtime class dictionary)
- hints.battle.schemas.newbie.INewbieBattleHintsController - **DECLARES_METHOD** -> hints.battle.schemas.newbie.INewbieBattleHintsController.isUserSettingEnabled (Runtime class dictionary)
- hints.battle.schemas.newbie - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- hints.battle.schemas.newbie.NewbieClientHintModel - **INHERITS** -> hints.battle.schemas.base.ClientHintModel (Runtime class __bases__)
- hints.battle.schemas.newbie.NewbieClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.newbie.NewbieClientHintModel.canBeShown (Runtime class dictionary)
- hints.battle.schemas.newbie.NewbieClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.newbie.NewbieClientHintModel.validate (Runtime class dictionary)
- hints.battle.schemas.newbie - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- hints.battle.schemas.newbie - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- hints.battle.schemas.newbie.ClientHintSchema - **INHERITS** -> hints_common.battle.schemas.base.CommonHintSchema (Runtime class __bases__)
- hints.battle.schemas.newbie.ClientHintHistoryModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.newbie.ClientHintHistoryModel - **DECLARES_METHOD** -> hints.battle.schemas.newbie.ClientHintHistoryModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.newbie - **IMPORTS** -> typing (Runtime module namespace reference)