# BasicMine

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/BasicMine
- **Objects:** 13
- **Updated:** 2026-12-02 10:56:43

## Objects

### BasicMine

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/BasicMine.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BasicMine", 
    "EntityWorldObject", 
    "absolute_import", 
    "loadMines"
  ]
}

### BasicMine.BasicMine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_loadWorldObject", 
    "_registerWorldObject", 
    "set_isActivated", 
    "set_isDetonated", 
    "set_isMarkerEnabled"
  ], 
  "bases": [
    "entity_world_object.EntityWorldObject"
  ]
}

### BasicMine.BasicMine._loadWorldObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BasicMine.BasicMine"
}

### BasicMine.BasicMine._registerWorldObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BasicMine.BasicMine"
}

### BasicMine.BasicMine.set_isActivated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BasicMine.BasicMine"
}

### BasicMine.BasicMine.set_isDetonated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BasicMine.BasicMine"
}

### BasicMine.BasicMine.set_isMarkerEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BasicMine.BasicMine"
}

**Additional Topics:** Battle Interface and HUD

### BasicMine.EntityWorldObject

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

**Additional Topics:** BigWorld Engine, Entities and Components

### BasicMine.EntityWorldObject._loadWorldObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BasicMine.EntityWorldObject"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### BasicMine.EntityWorldObject._registerWorldObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BasicMine.EntityWorldObject"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### BasicMine.EntityWorldObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BasicMine.EntityWorldObject"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### BasicMine.EntityWorldObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BasicMine.EntityWorldObject"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### BasicMine.loadMines

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- BasicMine.EntityWorldObject - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- BasicMine.EntityWorldObject - **DECLARES_METHOD** -> BasicMine.EntityWorldObject.onLeaveWorld (Runtime class dictionary)
- BasicMine.EntityWorldObject - **DECLARES_METHOD** -> BasicMine.EntityWorldObject.onEnterWorld (Runtime class dictionary)
- BasicMine.EntityWorldObject - **DECLARES_METHOD** -> BasicMine.EntityWorldObject._loadWorldObject (Runtime class dictionary)
- BasicMine.EntityWorldObject - **DECLARES_METHOD** -> BasicMine.EntityWorldObject._registerWorldObject (Runtime class dictionary)
- BasicMine.BasicMine - **INHERITS** -> entity_world_object.EntityWorldObject (Runtime class __bases__)
- BasicMine.BasicMine - **DECLARES_METHOD** -> BasicMine.BasicMine.set_isDetonated (Runtime class dictionary)
- BasicMine.BasicMine - **DECLARES_METHOD** -> BasicMine.BasicMine.set_isActivated (Runtime class dictionary)
- BasicMine.BasicMine - **DECLARES_METHOD** -> BasicMine.BasicMine._registerWorldObject (Runtime class dictionary)
- BasicMine.BasicMine - **DECLARES_METHOD** -> BasicMine.BasicMine._loadWorldObject (Runtime class dictionary)
- BasicMine.BasicMine - **DECLARES_METHOD** -> BasicMine.BasicMine.set_isMarkerEnabled (Runtime class dictionary)