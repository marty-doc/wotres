# ResourceWellAccountComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/ResourceWellAccountComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:03

## Objects

### ResourceWellAccountComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/ResourceWellAccountComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "BaseAccountExtensionComponent", 
    "CMD_RESOURCE_WELL_PUT", 
    "CMD_RESOURCE_WELL_TAKE", 
    "ResourceWellAccountComponent", 
    "_getAccountRepository", 
    "absolute_import", 
    "json", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### ResourceWellAccountComponent.BaseAccountExtensionComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### ResourceWellAccountComponent.BaseAccountExtensionComponent.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ResourceWellAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### ResourceWellAccountComponent.BaseAccountExtensionComponent.base

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ResourceWellAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### ResourceWellAccountComponent.BaseAccountExtensionComponent.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ResourceWellAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### ResourceWellAccountComponent.CMD_RESOURCE_WELL_PUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10102

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### ResourceWellAccountComponent.CMD_RESOURCE_WELL_TAKE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10103

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### ResourceWellAccountComponent.ResourceWellAccountComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "putResources", 
    "takeBack"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### ResourceWellAccountComponent.ResourceWellAccountComponent.putResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resources, reward, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ResourceWellAccountComponent.ResourceWellAccountComponent"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### ResourceWellAccountComponent.ResourceWellAccountComponent.takeBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ResourceWellAccountComponent.ResourceWellAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### ResourceWellAccountComponent._getAccountRepository

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- ResourceWellAccountComponent - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- ResourceWellAccountComponent - **IMPORTS** -> json (Runtime module namespace reference)
- ResourceWellAccountComponent.ResourceWellAccountComponent - **INHERITS** -> BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- ResourceWellAccountComponent.ResourceWellAccountComponent - **DECLARES_METHOD** -> ResourceWellAccountComponent.ResourceWellAccountComponent.takeBack (Runtime class dictionary)
- ResourceWellAccountComponent.ResourceWellAccountComponent - **DECLARES_METHOD** -> ResourceWellAccountComponent.ResourceWellAccountComponent.putResources (Runtime class dictionary)
- ResourceWellAccountComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- ResourceWellAccountComponent.BaseAccountExtensionComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- ResourceWellAccountComponent.BaseAccountExtensionComponent - **DECLARES_METHOD** -> ResourceWellAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- ResourceWellAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> ResourceWellAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- ResourceWellAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> ResourceWellAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)