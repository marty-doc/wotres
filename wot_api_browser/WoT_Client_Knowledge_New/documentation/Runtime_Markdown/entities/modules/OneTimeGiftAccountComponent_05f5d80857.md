# OneTimeGiftAccountComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/OneTimeGiftAccountComponent
- **Objects:** 12
- **Updated:** 2026-12-02 10:57:00

## Objects

### OneTimeGiftAccountComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/OneTimeGiftAccountComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseAccountExtensionComponent", 
    "OneTimeGiftAccountComponent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "one_time_gift_account_commands"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### OneTimeGiftAccountComponent.BaseAccountExtensionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "account", 
    "base", 
    "instance"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### OneTimeGiftAccountComponent.BaseAccountExtensionComponent.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OneTimeGiftAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### OneTimeGiftAccountComponent.BaseAccountExtensionComponent.base

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OneTimeGiftAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### OneTimeGiftAccountComponent.BaseAccountExtensionComponent.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### OneTimeGiftAccountComponent.OneTimeGiftAccountComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "requestCollectorsCompensation", 
    "requestOneTimeGift", 
    "requestOneTimeGiftAdditionalReward", 
    "requestWDRBranch", 
    "requestWDRBranchCompensation"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestCollectorsCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftAccountComponent.OneTimeGiftAccountComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestOneTimeGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchToReceive, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftAccountComponent.OneTimeGiftAccountComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestOneTimeGiftAdditionalReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftAccountComponent.OneTimeGiftAccountComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestWDRBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchToReceive, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftAccountComponent.OneTimeGiftAccountComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestWDRBranchCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftAccountComponent.OneTimeGiftAccountComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### OneTimeGiftAccountComponent._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- OneTimeGiftAccountComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- OneTimeGiftAccountComponent.OneTimeGiftAccountComponent - **INHERITS** -> BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- OneTimeGiftAccountComponent.OneTimeGiftAccountComponent - **DECLARES_METHOD** -> OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestCollectorsCompensation (Runtime class dictionary)
- OneTimeGiftAccountComponent.OneTimeGiftAccountComponent - **DECLARES_METHOD** -> OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestWDRBranch (Runtime class dictionary)
- OneTimeGiftAccountComponent.OneTimeGiftAccountComponent - **DECLARES_METHOD** -> OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestWDRBranchCompensation (Runtime class dictionary)
- OneTimeGiftAccountComponent.OneTimeGiftAccountComponent - **DECLARES_METHOD** -> OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestOneTimeGift (Runtime class dictionary)
- OneTimeGiftAccountComponent.OneTimeGiftAccountComponent - **DECLARES_METHOD** -> OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestOneTimeGiftAdditionalReward (Runtime class dictionary)
- OneTimeGiftAccountComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- OneTimeGiftAccountComponent.BaseAccountExtensionComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- OneTimeGiftAccountComponent.BaseAccountExtensionComponent - **DECLARES_METHOD** -> OneTimeGiftAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- OneTimeGiftAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> OneTimeGiftAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- OneTimeGiftAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> OneTimeGiftAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- OneTimeGiftAccountComponent - **IMPORTS** -> one_time_gift_common.one_time_gift_account_commands (Runtime module namespace reference)