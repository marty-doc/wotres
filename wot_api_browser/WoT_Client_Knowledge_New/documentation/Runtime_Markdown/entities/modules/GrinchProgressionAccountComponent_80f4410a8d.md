# GrinchProgressionAccountComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/GrinchProgressionAccountComponent
- **Objects:** 10
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchProgressionAccountComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/GrinchProgressionAccountComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseAccountExtensionComponent", 
    "CMD_GP_OPEN_STEP", 
    "CMD_GP_RESET_REWARDS", 
    "GrinchProgressionAccountComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### GrinchProgressionAccountComponent.BaseAccountExtensionComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### GrinchProgressionAccountComponent.BaseAccountExtensionComponent.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchProgressionAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### GrinchProgressionAccountComponent.BaseAccountExtensionComponent.base

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchProgressionAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### GrinchProgressionAccountComponent.BaseAccountExtensionComponent.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### GrinchProgressionAccountComponent.CMD_GP_OPEN_STEP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

29402

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### GrinchProgressionAccountComponent.CMD_GP_RESET_REWARDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

29403

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### GrinchProgressionAccountComponent.GrinchProgressionAccountComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "openStep", 
    "resetProgression"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### GrinchProgressionAccountComponent.GrinchProgressionAccountComponent.openStep

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountComponent.GrinchProgressionAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### GrinchProgressionAccountComponent.GrinchProgressionAccountComponent.resetProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountComponent.GrinchProgressionAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- GrinchProgressionAccountComponent.GrinchProgressionAccountComponent - **INHERITS** -> BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- GrinchProgressionAccountComponent.GrinchProgressionAccountComponent - **DECLARES_METHOD** -> GrinchProgressionAccountComponent.GrinchProgressionAccountComponent.resetProgression (Runtime class dictionary)
- GrinchProgressionAccountComponent.GrinchProgressionAccountComponent - **DECLARES_METHOD** -> GrinchProgressionAccountComponent.GrinchProgressionAccountComponent.openStep (Runtime class dictionary)
- GrinchProgressionAccountComponent.BaseAccountExtensionComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- GrinchProgressionAccountComponent.BaseAccountExtensionComponent - **DECLARES_METHOD** -> GrinchProgressionAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- GrinchProgressionAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> GrinchProgressionAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- GrinchProgressionAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> GrinchProgressionAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)