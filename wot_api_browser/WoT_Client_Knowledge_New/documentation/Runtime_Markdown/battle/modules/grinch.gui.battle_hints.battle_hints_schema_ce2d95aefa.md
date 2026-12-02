# grinch.gui.battle_hints.battle_hints_schema

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/grinch.gui.battle_hints.battle_hints_schema
- **Objects:** 34
- **Updated:** 2026-12-02 11:00:23

## Objects

### grinch.gui.battle_hints.battle_hints_schema

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/battle_hints/battle_hints_schema.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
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
    "CommonHintPropsModel", 
    "CommonHintPropsSchema", 
    "GrinchEventHintModel", 
    "GrinchEventHintTextModel", 
    "GrinchEventHintTextSchema", 
    "GrinchHintPropsModel", 
    "GrinchHintPropsSchema", 
    "absolute_import", 
    "fields", 
    "hintPropsSchema", 
    "hintSchema", 
    "hintTextSchema", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.CHMHistoryType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.CHMLifecycleType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.CHMSoundType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.CHMVisualType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel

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

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel._createVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel.canBeShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel.createVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.ClientHintSchema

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

### grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel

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

### grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel._createMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (raw=, key=, template=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel.message

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.ClientHintTextSchema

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

### grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel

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

### grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel._prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_reprArgs", 
    "_uniqueName", 
    "component", 
    "name", 
    "priority", 
    "scope", 
    "skipOverlay", 
    "unique", 
    "uniqueName"
  ], 
  "bases": [
    "dict2model.extensions.battle_type.BattleTypesModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsSchema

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
    "dict2model.extensions.battle_type.BattleTypesSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintModel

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
    "hints.battle.schemas.base.ClientHintModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_subtitle", 
    "hasBanner", 
    "subtitle", 
    "subtitleKey"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintTextModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextModel.subtitle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### grinch.gui.battle_hints.battle_hints_schema.GrinchHintPropsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "icon", 
    "showCountdown"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintPropsModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.GrinchHintPropsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintPropsSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.hintPropsSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "grinch.gui.battle_hints.battle_hints_schema.GrinchHintPropsSchema"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_hints.battle_hints_schema.hintTextSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextSchema"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

## Relationships

- grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel - **INHERITS** -> hints_common.battle.schemas.base.SchemaDependentModel (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel - **DECLARES_METHOD** -> grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel._reprArgs (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel - **DECLARES_METHOD** -> grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel._prepare (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel - **DECLARES_METHOD** -> grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel.create (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel - **DECLARES_METHOD** -> grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel._createMessage (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel - **DECLARES_METHOD** -> grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel._reprArgs (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel - **DECLARES_PROPERTY** -> grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel.message (Runtime property descriptor)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel - **INHERITS** -> hints_common.battle.schemas.base.CommonHintModel (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel - **DECLARES_METHOD** -> grinch.gui.battle_hints.battle_hints_schema.ClientHintModel._reprArgs (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel - **DECLARES_METHOD** -> grinch.gui.battle_hints.battle_hints_schema.ClientHintModel._createVO (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel - **DECLARES_METHOD** -> grinch.gui.battle_hints.battle_hints_schema.ClientHintModel.createVO (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel - **DECLARES_METHOD** -> grinch.gui.battle_hints.battle_hints_schema.ClientHintModel._formatMessage (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel - **DECLARES_METHOD** -> grinch.gui.battle_hints.battle_hints_schema.ClientHintModel.canBeShown (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel - **DECLARES_METHOD** -> grinch.gui.battle_hints.battle_hints_schema.ClientHintModel.validate (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintModel - **INHERITS** -> hints.battle.schemas.base.ClientHintModel (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.GrinchHintPropsModel - **INHERITS** -> hints_common.battle.schemas.base.CommonHintPropsModel (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextModel - **INHERITS** -> hints.battle.schemas.base.ClientHintTextModel (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextModel - **DECLARES_PROPERTY** -> grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextModel.subtitle (Runtime property descriptor)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsSchema - **INHERITS** -> dict2model.extensions.battle_type.BattleTypesSchema (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintTextSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel - **INHERITS** -> dict2model.extensions.battle_type.BattleTypesModel (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel - **DECLARES_METHOD** -> grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel._reprArgs (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel - **DECLARES_PROPERTY** -> grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel.uniqueName (Runtime property descriptor)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintSchema - **INHERITS** -> hints_common.battle.schemas.base.CommonHintSchema (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema - **EXPOSES_RUNTIME_INSTANCE** -> grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextSchema (Instance found in module global namespace)
- grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextSchema - **INHERITS** -> hints.battle.schemas.base.ClientHintTextSchema (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema - **EXPOSES_RUNTIME_INSTANCE** -> grinch.gui.battle_hints.battle_hints_schema.GrinchHintPropsSchema (Instance found in module global namespace)
- grinch.gui.battle_hints.battle_hints_schema.GrinchHintPropsSchema - **INHERITS** -> hints_common.battle.schemas.base.CommonHintPropsSchema (Runtime class __bases__)