# OpenBundleAccountComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/OpenBundleAccountComponent
- **Objects:** 9
- **Updated:** 2026-12-02 10:57:01

## Objects

### OpenBundleAccountComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/OpenBundleAccountComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AccountCommands", 
    "BaseAccountExtensionComponent", 
    "CMD_OPEN_BUNDLE_PROCESS_NEXT_STEP", 
    "OpenBundleAccountComponent", 
    "_getAccountRepository", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### OpenBundleAccountComponent.BaseAccountExtensionComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### OpenBundleAccountComponent.BaseAccountExtensionComponent.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OpenBundleAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### OpenBundleAccountComponent.BaseAccountExtensionComponent.base

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OpenBundleAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### OpenBundleAccountComponent.BaseAccountExtensionComponent.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OpenBundleAccountComponent.BaseAccountExtensionComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### OpenBundleAccountComponent.CMD_OPEN_BUNDLE_PROCESS_NEXT_STEP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10300

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### OpenBundleAccountComponent.OpenBundleAccountComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "processNextStep"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### OpenBundleAccountComponent.OpenBundleAccountComponent.processNextStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, stepNumber, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OpenBundleAccountComponent.OpenBundleAccountComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### OpenBundleAccountComponent._getAccountRepository

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

## Relationships

- OpenBundleAccountComponent.OpenBundleAccountComponent - **INHERITS** -> BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- OpenBundleAccountComponent.OpenBundleAccountComponent - **DECLARES_METHOD** -> OpenBundleAccountComponent.OpenBundleAccountComponent.processNextStep (Runtime class dictionary)
- OpenBundleAccountComponent - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- OpenBundleAccountComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- OpenBundleAccountComponent.BaseAccountExtensionComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- OpenBundleAccountComponent.BaseAccountExtensionComponent - **DECLARES_METHOD** -> OpenBundleAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- OpenBundleAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> OpenBundleAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- OpenBundleAccountComponent.BaseAccountExtensionComponent - **DECLARES_PROPERTY** -> OpenBundleAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)