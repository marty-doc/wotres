# HolidayOpsComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/HolidayOpsComponent
- **Objects:** 6
- **Updated:** 2026-12-02 10:56:54

## Objects

### HolidayOpsComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/HolidayOpsComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseAccountExtensionComponent", 
    "HolidayOpsComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### HolidayOpsComponent.BaseAccountExtensionComponent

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

### HolidayOpsComponent.BaseAccountExtensionComponent.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HolidayOpsComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### HolidayOpsComponent.BaseAccountExtensionComponent.base

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HolidayOpsComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### HolidayOpsComponent.BaseAccountExtensionComponent.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### HolidayOpsComponent.HolidayOpsComponent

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

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- HolidayOpsComponent.HolidayOpsComponent - **INHERITS** -> BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- HolidayOpsComponent.BaseAccountExtensionComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- HolidayOpsComponent.BaseAccountExtensionComponent - **DECLARES_METHOD** -> HolidayOpsComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- HolidayOpsComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> HolidayOpsComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- HolidayOpsComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> HolidayOpsComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)