# tutorial.data.has_id

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.data.has_id
- **Objects:** 16
- **Updated:** 2026-12-02 11:23:08

## Objects

### tutorial.data.has_id

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/data/has_id.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "HasID", 
    "HasIDAndTarget", 
    "HasTargetID", 
    "IHasID", 
    "IHasTargetID"
  ]
}

### tutorial.data.has_id.HasID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getID", 
    "getType", 
    "setID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasID"
  ]
}

### tutorial.data.has_id.HasID.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.has_id.HasID"
}

### tutorial.data.has_id.HasID.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.has_id.HasID"
}

### tutorial.data.has_id.HasID.setID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.has_id.HasID"
}

### tutorial.data.has_id.HasIDAndTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.has_id.HasID", 
    "tutorial.data.has_id.HasTargetID"
  ]
}

### tutorial.data.has_id.HasTargetID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getTargetID", 
    "setTargetID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasTargetID"
  ]
}

### tutorial.data.has_id.HasTargetID.getTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.has_id.HasTargetID"
}

### tutorial.data.has_id.HasTargetID.setTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.has_id.HasTargetID"
}

### tutorial.data.has_id.IHasID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "getID", 
    "setID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.has_id.IHasID.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.has_id.IHasID"
}

### tutorial.data.has_id.IHasID.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.has_id.IHasID"
}

### tutorial.data.has_id.IHasID.setID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.has_id.IHasID"
}

### tutorial.data.has_id.IHasTargetID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTargetID", 
    "setTargetID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.has_id.IHasTargetID.getTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.has_id.IHasTargetID"
}

### tutorial.data.has_id.IHasTargetID.setTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.has_id.IHasTargetID"
}

## Relationships

- tutorial.data.has_id.HasID - **INHERITS** -> tutorial.data.has_id.IHasID (Runtime class __bases__)
- tutorial.data.has_id.HasID - **DECLARES_METHOD** -> tutorial.data.has_id.HasID.setID (Runtime class dictionary)
- tutorial.data.has_id.HasID - **DECLARES_METHOD** -> tutorial.data.has_id.HasID.getType (Runtime class dictionary)
- tutorial.data.has_id.HasID - **DECLARES_METHOD** -> tutorial.data.has_id.HasID.getID (Runtime class dictionary)
- tutorial.data.has_id.HasIDAndTarget - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.has_id.HasIDAndTarget - **INHERITS** -> tutorial.data.has_id.HasTargetID (Runtime class __bases__)
- tutorial.data.has_id.HasTargetID - **INHERITS** -> tutorial.data.has_id.IHasTargetID (Runtime class __bases__)
- tutorial.data.has_id.HasTargetID - **DECLARES_METHOD** -> tutorial.data.has_id.HasTargetID.getTargetID (Runtime class dictionary)
- tutorial.data.has_id.HasTargetID - **DECLARES_METHOD** -> tutorial.data.has_id.HasTargetID.setTargetID (Runtime class dictionary)
- tutorial.data.has_id.IHasID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.has_id.IHasID - **DECLARES_METHOD** -> tutorial.data.has_id.IHasID.clear (Runtime class dictionary)
- tutorial.data.has_id.IHasID - **DECLARES_METHOD** -> tutorial.data.has_id.IHasID.setID (Runtime class dictionary)
- tutorial.data.has_id.IHasID - **DECLARES_METHOD** -> tutorial.data.has_id.IHasID.getID (Runtime class dictionary)
- tutorial.data.has_id.IHasTargetID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.has_id.IHasTargetID - **DECLARES_METHOD** -> tutorial.data.has_id.IHasTargetID.getTargetID (Runtime class dictionary)
- tutorial.data.has_id.IHasTargetID - **DECLARES_METHOD** -> tutorial.data.has_id.IHasTargetID.setTargetID (Runtime class dictionary)