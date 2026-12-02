# FLAccountBattleResultComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/FLAccountBattleResultComponent
- **Objects:** 6
- **Updated:** 2026-12-02 10:56:50

## Objects

### FLAccountBattleResultComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/FLAccountBattleResultComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseAccountExtensionComponent", 
    "FLAccountBattleResultComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### FLAccountBattleResultComponent.BaseAccountExtensionComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### FLAccountBattleResultComponent.BaseAccountExtensionComponent.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAccountBattleResultComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### FLAccountBattleResultComponent.BaseAccountExtensionComponent.base

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAccountBattleResultComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### FLAccountBattleResultComponent.BaseAccountExtensionComponent.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAccountBattleResultComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### FLAccountBattleResultComponent.FLAccountBattleResultComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- FLAccountBattleResultComponent.FLAccountBattleResultComponent - **INHERITS** -> BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- FLAccountBattleResultComponent.BaseAccountExtensionComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- FLAccountBattleResultComponent.BaseAccountExtensionComponent - **DECLARES_METHOD** -> FLAccountBattleResultComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- FLAccountBattleResultComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> FLAccountBattleResultComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- FLAccountBattleResultComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> FLAccountBattleResultComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)