# dog_tags_common.dog_tags_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dog_tags_common.dog_tags_storage
- **Objects:** 53
- **Updated:** 2026-12-02 10:58:52

## Objects

### dog_tags_common.dog_tags_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dog_tags_common/dog_tags_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "DEFAULT_GRADE", 
    "DogTagComponent", 
    "EMPTY_PROGRESS_RECORD", 
    "ExtraDataStorage", 
    "NO_PROGRESS", 
    "PlayerDogTag", 
    "PlayerDogTagStorage", 
    "ProgressRecord", 
    "ProgressStorage", 
    "SkillDataRecord", 
    "Storage", 
    "UnlockedComponentsStorage", 
    "absolute_import", 
    "componentConfigAdapter", 
    "namedtuple", 
    "typing", 
    "viewitems"
  ]
}

### dog_tags_common.dog_tags_storage.DEFAULT_GRADE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dog_tags_common.dog_tags_storage.DogTagComponent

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

### dog_tags_common.dog_tags_storage.DogTagComponent.compId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.DogTagComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.dog_tags_storage.DogTagComponent.componentDefinition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.DogTagComponent"
}

**Additional Topics:** Entities and Components, User Interface, XML and Game Configuration

### dog_tags_common.dog_tags_storage.DogTagComponent.grade

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.DogTagComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.dog_tags_storage.DogTagComponent.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.DogTagComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.dog_tags_storage.EMPTY_PROGRESS_RECORD

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "value", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "grade", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "dog_tags_common.dog_tags_storage.ProgressRecord"
}

### dog_tags_common.dog_tags_storage.ExtraDataStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "empty", 
    "getSkillData", 
    "key", 
    "skillDataKey"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### dog_tags_common.dog_tags_storage.ExtraDataStorage.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.ExtraDataStorage"
}

### dog_tags_common.dog_tags_storage.ExtraDataStorage.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.ExtraDataStorage"
}

### dog_tags_common.dog_tags_storage.ExtraDataStorage.getSkillData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.ExtraDataStorage"
}

**Additional Topics:** Crew and Skills

### dog_tags_common.dog_tags_storage.NO_PROGRESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dog_tags_common.dog_tags_storage.PlayerDogTag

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

### dog_tags_common.dog_tags_storage.PlayerDogTag.fromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dtDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTag"
}

### dog_tags_common.dog_tags_storage.PlayerDogTag.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTag"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.dog_tags_storage.PlayerDogTag.getComponentIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTag"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.dog_tags_storage.PlayerDogTag.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTag"
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "buildComponentForAccount", 
    "buildPlayerDogTag", 
    "default", 
    "empty", 
    "get", 
    "getData", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage.buildComponentForAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTagStorage"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage.buildPlayerDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTagStorage"
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTagStorage"
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTagStorage"
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTagStorage"
}

### dog_tags_common.dog_tags_storage.PlayerDogTagStorage.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.PlayerDogTagStorage"
}

### dog_tags_common.dog_tags_storage.ProgressRecord

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ProgressRecord(value, grade)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "grade", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### dog_tags_common.dog_tags_storage.ProgressRecord._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressRecord"
}

### dog_tags_common.dog_tags_storage.ProgressRecord._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ProgressRecord object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressRecord"
}

### dog_tags_common.dog_tags_storage.ProgressRecord._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ProgressRecord object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressRecord"
}

### dog_tags_common.dog_tags_storage.ProgressRecord.grade

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressRecord"
}

### dog_tags_common.dog_tags_storage.ProgressRecord.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressRecord"
}

### dog_tags_common.dog_tags_storage.ProgressStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "empty", 
    "get", 
    "getAllItems", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### dog_tags_common.dog_tags_storage.ProgressStorage.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressStorage"
}

### dog_tags_common.dog_tags_storage.ProgressStorage.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressStorage"
}

### dog_tags_common.dog_tags_storage.ProgressStorage.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressStorage"
}

### dog_tags_common.dog_tags_storage.ProgressStorage.getAllItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.ProgressStorage"
}

### dog_tags_common.dog_tags_storage.SkillDataRecord

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SkillDataRecord(date, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "date", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills

### dog_tags_common.dog_tags_storage.SkillDataRecord._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.SkillDataRecord"
}

**Additional Topics:** Crew and Skills

### dog_tags_common.dog_tags_storage.SkillDataRecord._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SkillDataRecord object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.SkillDataRecord"
}

**Additional Topics:** Crew and Skills

### dog_tags_common.dog_tags_storage.SkillDataRecord._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SkillDataRecord object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.SkillDataRecord"
}

**Additional Topics:** Crew and Skills

### dog_tags_common.dog_tags_storage.SkillDataRecord.date

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.SkillDataRecord"
}

**Additional Topics:** Crew and Skills

### dog_tags_common.dog_tags_storage.SkillDataRecord.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.dog_tags_storage.SkillDataRecord"
}

**Additional Topics:** Crew and Skills

### dog_tags_common.dog_tags_storage.Storage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "default", 
    "empty", 
    "key"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.dog_tags_storage.Storage.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.Storage"
}

### dog_tags_common.dog_tags_storage.Storage.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.Storage"
}

### dog_tags_common.dog_tags_storage.UnlockedComponentsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "empty", 
    "getAll", 
    "isUnlocked", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.UnlockedComponentsStorage"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.UnlockedComponentsStorage"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.getAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.UnlockedComponentsStorage"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.dog_tags_storage.UnlockedComponentsStorage"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.dog_tags_storage.componentConfigAdapter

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

### dog_tags_common.dog_tags_storage.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dog_tags_common.dog_tags_storage.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- dog_tags_common.dog_tags_storage.DogTagComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.DogTagComponent - **DECLARES_PROPERTY** -> dog_tags_common.dog_tags_storage.DogTagComponent.grade (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.DogTagComponent - **DECLARES_PROPERTY** -> dog_tags_common.dog_tags_storage.DogTagComponent.compId (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.DogTagComponent - **DECLARES_PROPERTY** -> dog_tags_common.dog_tags_storage.DogTagComponent.value (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.DogTagComponent - **DECLARES_PROPERTY** -> dog_tags_common.dog_tags_storage.DogTagComponent.componentDefinition (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.UnlockedComponentsStorage - **INHERITS** -> dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.UnlockedComponentsStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.default (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.UnlockedComponentsStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.getAll (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.UnlockedComponentsStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.isUnlocked (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.UnlockedComponentsStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.UnlockedComponentsStorage.empty (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.PlayerDogTag - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.PlayerDogTag.getComponentByType (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTag - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.PlayerDogTag.fromDict (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTag - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.PlayerDogTag.toDict (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTag - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.PlayerDogTag.getComponentIter (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.Storage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.Storage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.Storage.default (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.Storage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.Storage.empty (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ExtraDataStorage - **INHERITS** -> dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.ExtraDataStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.ExtraDataStorage.getSkillData (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ExtraDataStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.ExtraDataStorage.default (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ExtraDataStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.ExtraDataStorage.empty (Runtime class dictionary)
- dog_tags_common.dog_tags_storage - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- dog_tags_common.dog_tags_storage.SkillDataRecord - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.SkillDataRecord - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.SkillDataRecord._make (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.SkillDataRecord - **DECLARES_PROPERTY** -> dog_tags_common.dog_tags_storage.SkillDataRecord.value (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.SkillDataRecord - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.SkillDataRecord._replace (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.SkillDataRecord - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.SkillDataRecord._asdict (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.SkillDataRecord - **DECLARES_PROPERTY** -> dog_tags_common.dog_tags_storage.SkillDataRecord.date (Runtime property descriptor)
- dog_tags_common.dog_tags_storage - **IMPORTS** -> typing (Runtime module namespace reference)
- dog_tags_common.dog_tags_storage.ProgressRecord - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.ProgressRecord - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.ProgressRecord._make (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressRecord - **DECLARES_PROPERTY** -> dog_tags_common.dog_tags_storage.ProgressRecord.value (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.ProgressRecord - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.ProgressRecord._replace (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressRecord - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.ProgressRecord._asdict (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressRecord - **DECLARES_PROPERTY** -> dog_tags_common.dog_tags_storage.ProgressRecord.grade (Runtime property descriptor)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage - **INHERITS** -> dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.PlayerDogTagStorage.buildPlayerDogTag (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.PlayerDogTagStorage.get (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.PlayerDogTagStorage.default (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.PlayerDogTagStorage.buildComponentForAccount (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.PlayerDogTagStorage.empty (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.PlayerDogTagStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.PlayerDogTagStorage.getData (Runtime class dictionary)
- dog_tags_common.dog_tags_storage - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.dog_tags_storage.ProgressRecord (Instance found in module global namespace)
- dog_tags_common.dog_tags_storage.ProgressStorage - **INHERITS** -> dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- dog_tags_common.dog_tags_storage.ProgressStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.ProgressStorage.getAllItems (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.ProgressStorage.get (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.ProgressStorage.default (Runtime class dictionary)
- dog_tags_common.dog_tags_storage.ProgressStorage - **DECLARES_METHOD** -> dog_tags_common.dog_tags_storage.ProgressStorage.empty (Runtime class dictionary)