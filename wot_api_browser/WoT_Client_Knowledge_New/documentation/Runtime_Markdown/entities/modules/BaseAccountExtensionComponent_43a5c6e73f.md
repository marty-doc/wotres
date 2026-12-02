# BaseAccountExtensionComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/BaseAccountExtensionComponent
- **Objects:** 6
- **Updated:** 2026-12-02 10:56:43

## Objects

### BaseAccountExtensionComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/BaseAccountExtensionComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseAccountExtensionComponent", 
    "BigWorld", 
    "absolute_import", 
    "isPlayerAccount"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### BaseAccountExtensionComponent.BaseAccountExtensionComponent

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

### BaseAccountExtensionComponent.BaseAccountExtensionComponent.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### BaseAccountExtensionComponent.BaseAccountExtensionComponent.base

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### BaseAccountExtensionComponent.BaseAccountExtensionComponent.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### BaseAccountExtensionComponent.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

## Relationships

- BaseAccountExtensionComponent.BaseAccountExtensionComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- BaseAccountExtensionComponent.BaseAccountExtensionComponent - **DECLARES_METHOD** -> BaseAccountExtensionComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- BaseAccountExtensionComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> BaseAccountExtensionComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- BaseAccountExtensionComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> BaseAccountExtensionComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- BaseAccountExtensionComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)