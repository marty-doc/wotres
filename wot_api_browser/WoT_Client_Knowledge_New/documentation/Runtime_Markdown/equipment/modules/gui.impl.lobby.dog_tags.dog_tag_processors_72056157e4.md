# gui.impl.lobby.dog_tags.dog_tag_processors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.dog_tags.dog_tag_processors
- **Objects:** 10
- **Updated:** 2026-12-02 11:11:53

## Objects

### gui.impl.lobby.dog_tags.dog_tag_processors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dog_tags/dog_tag_processors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DEFAULT_GRADE", 
    "EMPTY_PROGRESS_RECORD", 
    "ProgressRecord", 
    "getCoupledDogTagProgress", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.dog_tags.dog_tag_processors.DEFAULT_GRADE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.dog_tags.dog_tag_processors.EMPTY_PROGRESS_RECORD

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ProgressRecord object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ProgressRecord object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord.grade

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.dog_tags.dog_tag_processors.getCoupledDogTagProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accDossierDescr, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord._make (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord.value (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord._replace (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord._asdict (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord.grade (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_processors - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tag_processors - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.dog_tags_storage.ProgressRecord (Instance found in module global namespace)