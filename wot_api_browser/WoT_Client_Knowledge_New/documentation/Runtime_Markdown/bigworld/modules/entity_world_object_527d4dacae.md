# entity_world_object

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/entity_world_object
- **Objects:** 6
- **Updated:** 2026-12-02 10:58:55

## Objects

### entity_world_object

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/entity_world_object.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "EntityWorldObject", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### entity_world_object.EntityWorldObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_loadWorldObject", 
    "_registerWorldObject", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### entity_world_object.EntityWorldObject._loadWorldObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "entity_world_object.EntityWorldObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### entity_world_object.EntityWorldObject._registerWorldObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "entity_world_object.EntityWorldObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### entity_world_object.EntityWorldObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "entity_world_object.EntityWorldObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### entity_world_object.EntityWorldObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "entity_world_object.EntityWorldObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

## Relationships

- entity_world_object.EntityWorldObject - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- entity_world_object.EntityWorldObject - **DECLARES_METHOD** -> entity_world_object.EntityWorldObject.onLeaveWorld (Runtime class dictionary)
- entity_world_object.EntityWorldObject - **DECLARES_METHOD** -> entity_world_object.EntityWorldObject.onEnterWorld (Runtime class dictionary)
- entity_world_object.EntityWorldObject - **DECLARES_METHOD** -> entity_world_object.EntityWorldObject._loadWorldObject (Runtime class dictionary)
- entity_world_object.EntityWorldObject - **DECLARES_METHOD** -> entity_world_object.EntityWorldObject._registerWorldObject (Runtime class dictionary)
- entity_world_object - **IMPORTS** -> BigWorld (Runtime module namespace reference)