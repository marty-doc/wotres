# cgf_client_common.game_object_holder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/cgf_client_common.game_object_holder
- **Objects:** 6
- **Updated:** 2026-12-02 10:57:52

## Objects

### cgf_client_common.game_object_holder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/cgf_client_common/game_object_holder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CGF", 
    "GameObjectHolder", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### cgf_client_common.game_object_holder.GameObjectHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_destroy", 
    "_reset", 
    "gameObject", 
    "spaceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### cgf_client_common.game_object_holder.GameObjectHolder._destroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_client_common.game_object_holder.GameObjectHolder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### cgf_client_common.game_object_holder.GameObjectHolder._reset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_client_common.game_object_holder.GameObjectHolder"
}

**Additional Topics:** Equipment and Consumables

### cgf_client_common.game_object_holder.GameObjectHolder.gameObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_client_common.game_object_holder.GameObjectHolder"
}

**Additional Topics:** Equipment and Consumables

### cgf_client_common.game_object_holder.GameObjectHolder.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_client_common.game_object_holder.GameObjectHolder"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

## Relationships

- cgf_client_common.game_object_holder.GameObjectHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_client_common.game_object_holder.GameObjectHolder - **DECLARES_METHOD** -> cgf_client_common.game_object_holder.GameObjectHolder._destroy (Runtime class dictionary)
- cgf_client_common.game_object_holder.GameObjectHolder - **DECLARES_PROPERTY** -> cgf_client_common.game_object_holder.GameObjectHolder.gameObject (Runtime property descriptor)
- cgf_client_common.game_object_holder.GameObjectHolder - **DECLARES_PROPERTY** -> cgf_client_common.game_object_holder.GameObjectHolder.spaceID (Runtime property descriptor)
- cgf_client_common.game_object_holder.GameObjectHolder - **DECLARES_METHOD** -> cgf_client_common.game_object_holder.GameObjectHolder._reset (Runtime class dictionary)
- cgf_client_common.game_object_holder - **IMPORTS** -> typing (Runtime module namespace reference)
- cgf_client_common.game_object_holder - **IMPORTS** -> CGF (Runtime module namespace reference)