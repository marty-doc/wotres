# serialization.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/serialization.utils
- **Objects:** 27
- **Updated:** 2026-12-02 11:22:43

## Objects

### serialization.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serialization/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ComponentBinDeserializer", 
    "ComponentBinSerializer", 
    "Dict", 
    "SerializableComponent", 
    "SerializableComponentChildType", 
    "Type", 
    "absolute_import", 
    "makeCompDescr", 
    "parseCompDescr"
  ]
}

### serialization.utils.ComponentBinDeserializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ComponentBinDeserializer__decodeArray", 
    "_ComponentBinDeserializer__decodeCustomType", 
    "_ComponentBinDeserializer__decodeString", 
    "decode", 
    "hasItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, k, path, next, wanted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.ComponentBinDeserializer._ComponentBinDeserializer__decodeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.ComponentBinDeserializer.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.ComponentBinDeserializer.hasItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, path, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.ComponentBinSerializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ComponentBinSerializer__serialize", 
    "_ComponentBinSerializer__serializeArray", 
    "_ComponentBinSerializer__serializeCustomType", 
    "_ComponentBinSerializer__serializeString", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.ComponentBinSerializer._ComponentBinSerializer__serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.ComponentBinSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.Dict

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

### serialization.utils.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.Dict"
}

### serialization.utils.SerializableComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SerializableComponent__eq", 
    "_SerializableComponent__writeStr", 
    "copy", 
    "customType", 
    "fields", 
    "isFilled", 
    "preview", 
    "to_dict", 
    "weak_eq"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.SerializableComponentChildType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### serialization.utils.Type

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

### serialization.utils.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.utils.Type"
}

### serialization.utils.makeCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customizationItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.utils.parseCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (CUSTOMIZATION_CLASSES, customizationElementCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- serialization.utils.ComponentBinSerializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.utils.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.utils.ComponentBinSerializer.serialize (Runtime class dictionary)
- serialization.utils.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.utils.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- serialization.utils.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.utils.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- serialization.utils.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.utils.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- serialization.utils.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.utils.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- serialization.utils.ComponentBinDeserializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.utils.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.utils.ComponentBinDeserializer.decode (Runtime class dictionary)
- serialization.utils.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.utils.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType (Runtime class dictionary)
- serialization.utils.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.utils.ComponentBinDeserializer._ComponentBinDeserializer__decodeString (Runtime class dictionary)
- serialization.utils.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.utils.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray (Runtime class dictionary)
- serialization.utils.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.utils.ComponentBinDeserializer.hasItem (Runtime class dictionary)
- serialization.utils.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- serialization.utils.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- serialization.utils.Dict - **DECLARES_METHOD** -> serialization.utils.Dict._gorg (Runtime class dictionary)
- serialization.utils.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- serialization.utils.Type - **DECLARES_METHOD** -> serialization.utils.Type._gorg (Runtime class dictionary)
- serialization.utils.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.utils.SerializableComponent - **DECLARES_METHOD** -> serialization.utils.SerializableComponent.weak_eq (Runtime class dictionary)
- serialization.utils.SerializableComponent - **DECLARES_METHOD** -> serialization.utils.SerializableComponent.to_dict (Runtime class dictionary)
- serialization.utils.SerializableComponent - **DECLARES_METHOD** -> serialization.utils.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serialization.utils.SerializableComponent - **DECLARES_METHOD** -> serialization.utils.SerializableComponent.isFilled (Runtime class dictionary)
- serialization.utils.SerializableComponent - **DECLARES_METHOD** -> serialization.utils.SerializableComponent.copy (Runtime class dictionary)
- serialization.utils.SerializableComponent - **DECLARES_METHOD** -> serialization.utils.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)