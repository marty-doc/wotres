# dog_tags_common.player_dog_tag

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dog_tags_common.player_dog_tag
- **Objects:** 22
- **Updated:** 2026-12-02 10:58:52

## Objects

### dog_tags_common.player_dog_tag

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dog_tags_common/player_dog_tag.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ComponentViewType", 
    "DisplayableDogTag", 
    "DogTagComponent", 
    "PlayerDogTag", 
    "SoftException", 
    "absolute_import", 
    "componentConfigAdapter", 
    "typing", 
    "viewvalues"
  ]
}

### dog_tags_common.player_dog_tag.ComponentViewType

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

**Additional Topics:** User Interface, Entities and Components

### dog_tags_common.player_dog_tag.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.player_dog_tag.ComponentViewType"
}

**Additional Topics:** User Interface, Entities and Components

### dog_tags_common.player_dog_tag.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.player_dog_tag.ComponentViewType"
}

**Additional Topics:** User Interface, Entities and Components

### dog_tags_common.player_dog_tag.DisplayableDogTag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "fromDict", 
    "getClanTag", 
    "getComponentByType", 
    "getNickName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.player_dog_tag.DisplayableDogTag.fromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dtDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.player_dog_tag.DisplayableDogTag"
}

### dog_tags_common.player_dog_tag.DisplayableDogTag.getClanTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.player_dog_tag.DisplayableDogTag"
}

**Additional Topics:** Clans and Team Play

### dog_tags_common.player_dog_tag.DisplayableDogTag.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.player_dog_tag.DisplayableDogTag"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.player_dog_tag.DisplayableDogTag.getNickName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.player_dog_tag.DisplayableDogTag"
}

### dog_tags_common.player_dog_tag.DogTagComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "compId", 
    "componentDefinition", 
    "grade", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.player_dog_tag.DogTagComponent.compId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.player_dog_tag.DogTagComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.player_dog_tag.DogTagComponent.componentDefinition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.player_dog_tag.DogTagComponent"
}

**Additional Topics:** Entities and Components, User Interface, XML and Game Configuration

### dog_tags_common.player_dog_tag.DogTagComponent.grade

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.player_dog_tag.DogTagComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.player_dog_tag.DogTagComponent.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.player_dog_tag.DogTagComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.player_dog_tag.PlayerDogTag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "fromDict", 
    "getComponentByType", 
    "getComponentIter", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.player_dog_tag.PlayerDogTag.fromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dtDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.player_dog_tag.PlayerDogTag"
}

### dog_tags_common.player_dog_tag.PlayerDogTag.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.player_dog_tag.PlayerDogTag"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.player_dog_tag.PlayerDogTag.getComponentIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.player_dog_tag.PlayerDogTag"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.player_dog_tag.PlayerDogTag.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.player_dog_tag.PlayerDogTag"
}

### dog_tags_common.player_dog_tag.SoftException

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

**Additional Topics:** Logging and Diagnostics

### dog_tags_common.player_dog_tag.componentConfigAdapter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### dog_tags_common.player_dog_tag.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- dog_tags_common.player_dog_tag.DisplayableDogTag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dog_tags_common.player_dog_tag.DisplayableDogTag - **DECLARES_METHOD** -> dog_tags_common.player_dog_tag.DisplayableDogTag.getComponentByType (Runtime class dictionary)
- dog_tags_common.player_dog_tag.DisplayableDogTag - **DECLARES_METHOD** -> dog_tags_common.player_dog_tag.DisplayableDogTag.getClanTag (Runtime class dictionary)
- dog_tags_common.player_dog_tag.DisplayableDogTag - **DECLARES_METHOD** -> dog_tags_common.player_dog_tag.DisplayableDogTag.getNickName (Runtime class dictionary)
- dog_tags_common.player_dog_tag.DisplayableDogTag - **DECLARES_METHOD** -> dog_tags_common.player_dog_tag.DisplayableDogTag.fromDict (Runtime class dictionary)
- dog_tags_common.player_dog_tag.DogTagComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dog_tags_common.player_dog_tag.DogTagComponent - **DECLARES_PROPERTY** -> dog_tags_common.player_dog_tag.DogTagComponent.grade (Runtime property descriptor)
- dog_tags_common.player_dog_tag.DogTagComponent - **DECLARES_PROPERTY** -> dog_tags_common.player_dog_tag.DogTagComponent.compId (Runtime property descriptor)
- dog_tags_common.player_dog_tag.DogTagComponent - **DECLARES_PROPERTY** -> dog_tags_common.player_dog_tag.DogTagComponent.value (Runtime property descriptor)
- dog_tags_common.player_dog_tag.DogTagComponent - **DECLARES_PROPERTY** -> dog_tags_common.player_dog_tag.DogTagComponent.componentDefinition (Runtime property descriptor)
- dog_tags_common.player_dog_tag.PlayerDogTag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dog_tags_common.player_dog_tag.PlayerDogTag - **DECLARES_METHOD** -> dog_tags_common.player_dog_tag.PlayerDogTag.getComponentByType (Runtime class dictionary)
- dog_tags_common.player_dog_tag.PlayerDogTag - **DECLARES_METHOD** -> dog_tags_common.player_dog_tag.PlayerDogTag.fromDict (Runtime class dictionary)
- dog_tags_common.player_dog_tag.PlayerDogTag - **DECLARES_METHOD** -> dog_tags_common.player_dog_tag.PlayerDogTag.toDict (Runtime class dictionary)
- dog_tags_common.player_dog_tag.PlayerDogTag - **DECLARES_METHOD** -> dog_tags_common.player_dog_tag.PlayerDogTag.getComponentIter (Runtime class dictionary)
- dog_tags_common.player_dog_tag.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.player_dog_tag.ComponentViewType - **DECLARES_METHOD** -> dog_tags_common.player_dog_tag.ComponentViewType._member_type_ (Runtime class dictionary)
- dog_tags_common.player_dog_tag.ComponentViewType - **DECLARES_METHOD** -> dog_tags_common.player_dog_tag.ComponentViewType.getTabIdx (Runtime class dictionary)
- dog_tags_common.player_dog_tag - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- dog_tags_common.player_dog_tag - **IMPORTS** -> typing (Runtime module namespace reference)
- dog_tags_common.player_dog_tag.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)