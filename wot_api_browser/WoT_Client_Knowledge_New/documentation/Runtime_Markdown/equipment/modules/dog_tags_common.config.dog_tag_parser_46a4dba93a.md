# dog_tags_common.config.dog_tag_parser

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dog_tags_common.config.dog_tag_parser
- **Objects:** 29
- **Updated:** 2026-12-02 10:58:51

## Objects

### dog_tags_common.config.dog_tag_parser

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dog_tags_common/config/dog_tag_parser.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ComponentNumberType", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "DOG_TAGS_FILE", 
    "IS_BASEAPP", 
    "IS_CLIENT", 
    "PARAM_PARSERS", 
    "ParameterType", 
    "ParseException", 
    "ResMgr", 
    "SoftException", 
    "Visibility", 
    "_parseBool", 
    "_parseFloatList", 
    "_parseInt", 
    "_parseIntList", 
    "_parseNumberType", 
    "_parseSection", 
    "_parseStr", 
    "_parseStrList", 
    "_parseType", 
    "_parseViewType", 
    "absolute_import", 
    "dtf", 
    "readDogTags", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.dog_tag_parser.ComponentNumberType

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

### dog_tags_common.config.dog_tag_parser.ComponentNumberType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.dog_tag_parser.ComponentNumberType"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### dog_tags_common.config.dog_tag_parser.ComponentPurpose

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

### dog_tags_common.config.dog_tag_parser.ComponentPurpose._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.dog_tag_parser.ComponentPurpose"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### dog_tags_common.config.dog_tag_parser.ComponentViewType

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

### dog_tags_common.config.dog_tag_parser.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.dog_tag_parser.ComponentViewType"
}

**Additional Topics:** User Interface, Entities and Components, Resources and Configuration

### dog_tags_common.config.dog_tag_parser.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.dog_tag_parser.ComponentViewType"
}

**Additional Topics:** User Interface, Entities and Components, Resources and Configuration

### dog_tags_common.config.dog_tag_parser.DOG_TAGS_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/dog_tags/dog_tags.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.dog_tag_parser.IS_BASEAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Resources and Configuration

### dog_tags_common.config.dog_tag_parser.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration

### dog_tags_common.config.dog_tag_parser.ParameterType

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

### dog_tags_common.config.dog_tag_parser.ParameterType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.dog_tag_parser.ParameterType"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.dog_tag_parser.ParseException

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

### dog_tags_common.config.dog_tag_parser.SoftException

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

### dog_tags_common.config.dog_tag_parser.Visibility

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

### dog_tags_common.config.dog_tag_parser.Visibility._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.config.dog_tag_parser.Visibility"
}

**Additional Topics:** Detection and Visibility, Resources and Configuration

### dog_tags_common.config.dog_tag_parser._parseBool

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrValue, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.dog_tag_parser._parseFloatList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrValue, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.dog_tag_parser._parseInt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrValue, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.dog_tag_parser._parseIntList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrValue, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.dog_tag_parser._parseNumberType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrValue, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.dog_tag_parser._parseSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sectionName, section, *builderAttrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### dog_tags_common.config.dog_tag_parser._parseStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrValue, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.dog_tag_parser._parseStrList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrValue, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.dog_tag_parser._parseType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrValue, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.dog_tag_parser._parseViewType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrValue, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### dog_tags_common.config.dog_tag_parser.readDogTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath=scripts/item_defs/dog_tags/dog_tags.xml)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.dog_tag_parser.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- dog_tags_common.config.dog_tag_parser.ParameterType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.ParameterType - **DECLARES_METHOD** -> dog_tags_common.config.dog_tag_parser.ParameterType._member_type_ (Runtime class dictionary)
- dog_tags_common.config.dog_tag_parser.ComponentPurpose - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.ComponentPurpose - **DECLARES_METHOD** -> dog_tags_common.config.dog_tag_parser.ComponentPurpose._member_type_ (Runtime class dictionary)
- dog_tags_common.config.dog_tag_parser - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- dog_tags_common.config.dog_tag_parser.ParseException - **INHERITS** -> dog_tags_common.config.common.DogTagsException (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.Visibility - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.Visibility - **DECLARES_METHOD** -> dog_tags_common.config.dog_tag_parser.Visibility._member_type_ (Runtime class dictionary)
- dog_tags_common.config.dog_tag_parser - **IMPORTS** -> dog_tags_common.config.dog_tag_framework (Runtime module namespace reference)
- dog_tags_common.config.dog_tag_parser.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.ComponentViewType - **DECLARES_METHOD** -> dog_tags_common.config.dog_tag_parser.ComponentViewType._member_type_ (Runtime class dictionary)
- dog_tags_common.config.dog_tag_parser.ComponentViewType - **DECLARES_METHOD** -> dog_tags_common.config.dog_tag_parser.ComponentViewType.getTabIdx (Runtime class dictionary)
- dog_tags_common.config.dog_tag_parser - **IMPORTS** -> typing (Runtime module namespace reference)
- dog_tags_common.config.dog_tag_parser.ComponentNumberType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.ComponentNumberType - **DECLARES_METHOD** -> dog_tags_common.config.dog_tag_parser.ComponentNumberType._member_type_ (Runtime class dictionary)