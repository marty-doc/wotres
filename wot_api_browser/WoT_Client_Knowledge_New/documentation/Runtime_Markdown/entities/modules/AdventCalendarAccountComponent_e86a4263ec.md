# AdventCalendarAccountComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AdventCalendarAccountComponent
- **Objects:** 7
- **Updated:** 2026-12-02 10:56:35

## Objects

### AdventCalendarAccountComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/AdventCalendarAccountComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AdventCalendarAccountComponent", 
    "BaseAccountExtensionComponent", 
    "absolute_import", 
    "advent_calendar_account_commands", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AdventCalendarAccountComponent.AdventCalendarAccountComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "openAdventCalendarDoor"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AdventCalendarAccountComponent.AdventCalendarAccountComponent.openAdventCalendarDoor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AdventCalendarAccountComponent.AdventCalendarAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AdventCalendarAccountComponent.BaseAccountExtensionComponent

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

### AdventCalendarAccountComponent.BaseAccountExtensionComponent.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AdventCalendarAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### AdventCalendarAccountComponent.BaseAccountExtensionComponent.base

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AdventCalendarAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### AdventCalendarAccountComponent.BaseAccountExtensionComponent.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AdventCalendarAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

## Relationships

- AdventCalendarAccountComponent.AdventCalendarAccountComponent - **INHERITS** -> BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- AdventCalendarAccountComponent.AdventCalendarAccountComponent - **DECLARES_METHOD** -> AdventCalendarAccountComponent.AdventCalendarAccountComponent.openAdventCalendarDoor (Runtime class dictionary)
- AdventCalendarAccountComponent.BaseAccountExtensionComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- AdventCalendarAccountComponent.BaseAccountExtensionComponent - **DECLARES_METHOD** -> AdventCalendarAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- AdventCalendarAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> AdventCalendarAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- AdventCalendarAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> AdventCalendarAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- AdventCalendarAccountComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- AdventCalendarAccountComponent - **IMPORTS** -> advent_calendar_common.advent_calendar_account_commands (Runtime module namespace reference)