# last_stand.gui.battle_hints.battle_hints_schemas

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.gui.battle_hints.battle_hints_schemas
- **Objects:** 35
- **Updated:** 2026-12-02 11:20:29

## Objects

### last_stand.gui.battle_hints.battle_hints_schemas

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_hints/battle_hints_schemas.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "CHMHistoryType", 
    "CHMLifecycleType", 
    "CHMSoundType", 
    "CHMVisualType", 
    "ClientHintModel", 
    "ClientHintSchema", 
    "ClientHintTextModel", 
    "ClientHintTextSchema", 
    "CommonHintContextModel", 
    "HMCPropsType", 
    "HTML_TEMPLATE_PATH", 
    "LSHintContextModel", 
    "LSHintModel", 
    "LSHintTextModel", 
    "LSHintTextSchema", 
    "R", 
    "absolute_import", 
    "backport", 
    "fields", 
    "hintContextSchema", 
    "hintSchema", 
    "hintTextSchema", 
    "makeHtmlString", 
    "schemas", 
    "validate", 
    "validateHintTextTemplate"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.CHMHistoryType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.CHMLifecycleType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.CHMSoundType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.CHMVisualType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel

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

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel._createVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel.canBeShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel.createVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintSchema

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_createMessage", 
    "_message", 
    "_reprArgs", 
    "highlight", 
    "key", 
    "message", 
    "raw", 
    "template"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel._createMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (raw=, key=, template=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel.message

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextSchema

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ctx", 
    "_prepare", 
    "_reprArgs", 
    "create"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.SchemaDependentModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel._prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.battle_hints.battle_hints_schemas.HMCPropsType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.HTML_TEMPLATE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

html_templates:battleHints

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintContextModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "extraPadding", 
    "isAdaptive", 
    "offsetY"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintContextModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createVO"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintModel._createVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.LSHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_messagePinnable", 
    "_reprArgs", 
    "_templateSmall", 
    "messagePinnable", 
    "templatePinnable", 
    "templateSmall"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintTextModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel.messagePinnable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel.templateSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextSchema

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
    "hints.battle.schemas.base.ClientHintTextSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.battle_hints.battle_hints_schemas.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.battle_hints.battle_hints_schemas.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_hints.battle_hints_schemas.validateHintTextTemplate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Security and Validation

## Relationships

- last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextSchema - **INHERITS** -> hints.battle.schemas.base.ClientHintTextSchema (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel - **INHERITS** -> hints_common.battle.schemas.base.SchemaDependentModel (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel._reprArgs (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel._prepare (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel.create (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel._createMessage (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel._reprArgs (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel - **DECLARES_PROPERTY** -> last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel.message (Runtime property descriptor)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel - **INHERITS** -> hints_common.battle.schemas.base.CommonHintModel (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel._reprArgs (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel._createVO (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel.createVO (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel._formatMessage (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel.canBeShown (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel.validate (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.battle_hints.battle_hints_schemas - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintModel - **INHERITS** -> hints.battle.schemas.base.ClientHintModel (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.LSHintModel._createVO (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel - **INHERITS** -> hints.battle.schemas.base.ClientHintTextModel (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel - **DECLARES_METHOD** -> last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel._reprArgs (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel - **DECLARES_PROPERTY** -> last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel.messagePinnable (Runtime property descriptor)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel - **DECLARES_PROPERTY** -> last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel.templateSmall (Runtime property descriptor)
- last_stand.gui.battle_hints.battle_hints_schemas - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintSchema - **INHERITS** -> hints_common.battle.schemas.base.CommonHintSchema (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintContextModel - **INHERITS** -> hints_common.battle.schemas.base.CommonHintContextModel (Runtime class __bases__)