# battle_modifiers_ext.battle_modifier.modifier_restrictions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_modifiers_ext.battle_modifier.modifier_restrictions
- **Objects:** 44
- **Updated:** 2026-12-02 10:57:30

## Objects

### battle_modifiers_ext.battle_modifier.modifier_restrictions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_restrictions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "Any", 
    "DataType", 
    "DataTypeValidator", 
    "Dict", 
    "IModifierValidator", 
    "IValueLimiter", 
    "IValueValidator", 
    "MaxLimiter", 
    "MaxValidator", 
    "MinLimiter", 
    "MinMaxLimiter", 
    "MinValidator", 
    "ModifierRestriction", 
    "Optional", 
    "Set", 
    "SoftException", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Type", 
    "UseType", 
    "UseTypeValidator", 
    "absolute_import", 
    "g_modifierValidators", 
    "getValueLimiter", 
    "modifier_readers", 
    "readRestrictions", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.DataType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "DICT", 
    "FLOAT", 
    "HASHABLE_DICT", 
    "HASHABLE_TYPES", 
    "ID_TO_NAME", 
    "INT", 
    "NAMES", 
    "NAME_TO_ID", 
    "STRING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "_validate"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.Dict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_errorMessage", 
    "_readConfig", 
    "_validate", 
    "arg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator._errorMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, paramId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "_validate", 
    "_validateValue"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, paramId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator._validateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxLimiter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MaxLimiter__max"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_errorMessage", 
    "_validateValue"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator._errorMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator._validateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MinLimiter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MinLimiter__min"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MinMaxLimiter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MinMaxLimiter__max", 
    "_MinMaxLimiter__min"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_errorMessage", 
    "_validateValue"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator._errorMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator._validateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_modifiers_ext.battle_modifier.modifier_restrictions.ModifierRestriction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "ID_TO_NAME", 
    "LIMITS", 
    "MAX", 
    "MIN", 
    "NAMES", 
    "NAME_TO_ID", 
    "USE_TYPES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.Set"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### battle_modifiers_ext.battle_modifier.modifier_restrictions.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.Tuple"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.Type"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.UseType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ADD", 
    "ALL", 
    "ALL_WITH_UNDEFINED", 
    "DIMENSIONAL_TYPES", 
    "ID_TO_NAME", 
    "MUL", 
    "NAMES", 
    "NAME_TO_ID", 
    "NON_DIMENSIONAL_TYPES", 
    "UNDEFINED", 
    "VAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorMessage", 
    "_readConfig", 
    "_validate"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator._errorMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_modifiers_ext.battle_modifier.modifier_restrictions.getValueLimiter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minValue, maxValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.readRestrictions

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_restrictions.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator._validate (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator._errorMessage (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.UseTypeValidator._readConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MinMaxLimiter - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator._readConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator._validate (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator._validateValue (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator._errorMessage (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.MinValidator._validateValue (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Dict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.Dict._gorg (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MinLimiter - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Type - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.Type._gorg (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxLimiter - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Set - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.Set._gorg (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueLimiter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.Tuple - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.Tuple._gorg (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.DataType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator._validate (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.DataTypeValidator._readConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator._readConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator._validate (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IModifierValidator._errorMessage (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.UseType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.IValueValidator (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator._errorMessage (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_restrictions.MaxValidator._validateValue (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_restrictions - **IMPORTS** -> battle_modifiers_ext.battle_modifier.modifier_readers (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifier.modifier_restrictions.ModifierRestriction - **INHERITS** -> __builtin__.object (Runtime class __bases__)