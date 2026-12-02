# dog_tags_common.config.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dog_tags_common.config.common
- **Objects:** 32
- **Updated:** 2026-12-02 10:58:51

## Objects

### dog_tags_common.config.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dog_tags_common/config/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BotDogTagStrategy", 
    "ComponentNumberType", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "DEDICATION_GRADES", 
    "DEFAULT_BOT_STRATEGY", 
    "DEFAULT_BOT_STRATEGY_DEVELOP", 
    "DEFAULT_GRADE", 
    "DOG_TAGS_FILE", 
    "DOG_TAGS_SCHEMA_FILE", 
    "DogTagsException", 
    "Enum", 
    "MAX_GRADE", 
    "NO_PROGRESS", 
    "ParameterType", 
    "ParseException", 
    "RANKED_SKILL_GRADES", 
    "SEND_NEW_GRADING_NOTIFICATION", 
    "SKILL_GRADES", 
    "STARTING_COMPONENT_TYPES", 
    "SoftException", 
    "TRIUMPH_GRADES", 
    "ValidateException", 
    "Visibility", 
    "absolute_import"
  ]
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.BotDogTagStrategy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.BotDogTagStrategy._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.common.BotDogTagStrategy"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.ComponentNumberType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "NUMBER", 
    "PERCENTAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### dog_tags_common.config.common.ComponentNumberType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.common.ComponentNumberType"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### dog_tags_common.config.common.ComponentPurpose

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BASE", 
    "COUPLED", 
    "DEDICATION", 
    "RANKED_SKILL", 
    "SKILL", 
    "TRIUMPH", 
    "TRIUMPH_MEDAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### dog_tags_common.config.common.ComponentPurpose._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.common.ComponentPurpose"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### dog_tags_common.config.common.ComponentViewType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Resources and Configuration

### dog_tags_common.config.common.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.common.ComponentViewType"
}

**Additional Topics:** User Interface, Entities and Components, Resources and Configuration

### dog_tags_common.config.common.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.common.ComponentViewType"
}

**Additional Topics:** User Interface, Entities and Components, Resources and Configuration

### dog_tags_common.config.common.DEDICATION_GRADES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.DEFAULT_BOT_STRATEGY

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "__objclass__", 
      "type": "enum.EnumMeta"
    }, 
    {
      "name": "_value_", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_name_", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "dog_tags_common.config.common.BotDogTagStrategy"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.DEFAULT_BOT_STRATEGY_DEVELOP

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "__objclass__", 
      "type": "enum.EnumMeta"
    }, 
    {
      "name": "_value_", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_name_", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "dog_tags_common.config.common.BotDogTagStrategy"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.DEFAULT_GRADE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.DOG_TAGS_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/dog_tags/dog_tags.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.DOG_TAGS_SCHEMA_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/dog_tags/dog_tags_schema.xsd

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.DogTagsException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### dog_tags_common.config.common.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.common.Enum"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.common.Enum"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.MAX_GRADE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.NO_PROGRESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.ParameterType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BOOL", 
    "FLOAT_LIST", 
    "INT", 
    "INT_LIST", 
    "NUMBER_TYPE", 
    "STR", 
    "STR_LIST", 
    "TYPE", 
    "VIEW_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.ParameterType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.common.ParameterType"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.ParseException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CAN_NOT_OPEN_XML", 
    "ERR_STR", 
    "PARAM_DUPLICITY", 
    "PATH", 
    "PREFIX", 
    "STARTING_COMPONENT_DUPLICITY", 
    "STARTING_COMPONENT_INVALID_ID", 
    "TAG_DUPLICITY", 
    "WRONG_PARAM_VALUE", 
    "XML_VALIDATION_FAILED"
  ], 
  "bases": [
    "dog_tags_common.config.common.DogTagsException"
  ]
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### dog_tags_common.config.common.RANKED_SKILL_GRADES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Resources and Configuration

### dog_tags_common.config.common.SKILL_GRADES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Resources and Configuration

### dog_tags_common.config.common.SoftException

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

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### dog_tags_common.config.common.TRIUMPH_GRADES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.common.ValidateException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CANNOT_BE_DEFAULT", 
    "DEFAULT_HIDDEN", 
    "DEFAULT_WRONG_GRADES", 
    "ERR_STR", 
    "HAS_GRADES", 
    "HAS_UNLOCK_KEY", 
    "PREFIX", 
    "SHOULD_BE_DEFAULT_OR_HAS_UNLOCK_KEY", 
    "STARTING_COMPONENT_INVALID_TYPE", 
    "STARTING_COMPONENT_NON_DEFAULT", 
    "STARTING_COMPONENT_WRONG_DATA", 
    "UNLOCK_KEY_AND_EXTERNAL_UNLOCK", 
    "WRONG_COUPLED_COMPONENT_ID", 
    "WRONG_NUMBER_OF_GRADES", 
    "WRONG_TYPE_VIEW_COMBINATION"
  ], 
  "bases": [
    "dog_tags_common.config.common.DogTagsException"
  ]
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration, Security and Validation

### dog_tags_common.config.common.Visibility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "SERVER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Detection and Visibility, Resources and Configuration

### dog_tags_common.config.common.Visibility._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.common.Visibility"
}

**Additional Topics:** Detection and Visibility, Resources and Configuration

## Relationships

- dog_tags_common.config.common.ComponentPurpose - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.config.common.ComponentPurpose - **DECLARES_METHOD** -> dog_tags_common.config.common.ComponentPurpose._member_type_ (Runtime class dictionary)
- dog_tags_common.config.common.ValidateException - **INHERITS** -> dog_tags_common.config.common.DogTagsException (Runtime class __bases__)
- dog_tags_common.config.common.DogTagsException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- dog_tags_common.config.common.ParseException - **INHERITS** -> dog_tags_common.config.common.DogTagsException (Runtime class __bases__)
- dog_tags_common.config.common.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- dog_tags_common.config.common.Visibility - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.config.common.Visibility - **DECLARES_METHOD** -> dog_tags_common.config.common.Visibility._member_type_ (Runtime class dictionary)
- dog_tags_common.config.common.ParameterType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.config.common.ParameterType - **DECLARES_METHOD** -> dog_tags_common.config.common.ParameterType._member_type_ (Runtime class dictionary)
- dog_tags_common.config.common - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.config.common.BotDogTagStrategy (Instance found in module global namespace)
- dog_tags_common.config.common.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dog_tags_common.config.common.Enum - **DECLARES_METHOD** -> dog_tags_common.config.common.Enum._member_type_ (Runtime class dictionary)
- dog_tags_common.config.common.Enum - **DECLARES_METHOD** -> dog_tags_common.config.common.Enum._convert (Runtime class dictionary)
- dog_tags_common.config.common.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.config.common.ComponentViewType - **DECLARES_METHOD** -> dog_tags_common.config.common.ComponentViewType._member_type_ (Runtime class dictionary)
- dog_tags_common.config.common.ComponentViewType - **DECLARES_METHOD** -> dog_tags_common.config.common.ComponentViewType.getTabIdx (Runtime class dictionary)
- dog_tags_common.config.common.ComponentNumberType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.config.common.ComponentNumberType - **DECLARES_METHOD** -> dog_tags_common.config.common.ComponentNumberType._member_type_ (Runtime class dictionary)
- dog_tags_common.config.common.BotDogTagStrategy - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.config.common.BotDogTagStrategy - **DECLARES_METHOD** -> dog_tags_common.config.common.BotDogTagStrategy._member_type_ (Runtime class dictionary)
- dog_tags_common.config.common - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.config.common.BotDogTagStrategy (Instance found in module global namespace)