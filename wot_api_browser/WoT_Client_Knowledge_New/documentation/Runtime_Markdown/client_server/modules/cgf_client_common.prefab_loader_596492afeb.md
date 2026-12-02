# cgf_client_common.prefab_loader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/cgf_client_common.prefab_loader
- **Objects:** 14
- **Updated:** 2026-12-02 10:57:52

## Objects

### cgf_client_common.prefab_loader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/cgf_client_common/prefab_loader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "GameObjectHolder", 
    "PrefabLoader", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### cgf_client_common.prefab_loader.GameObjectHolder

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### cgf_client_common.prefab_loader.GameObjectHolder._destroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_client_common.prefab_loader.GameObjectHolder"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### cgf_client_common.prefab_loader.GameObjectHolder._reset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_client_common.prefab_loader.GameObjectHolder"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### cgf_client_common.prefab_loader.GameObjectHolder.gameObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_client_common.prefab_loader.GameObjectHolder"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### cgf_client_common.prefab_loader.GameObjectHolder.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_client_common.prefab_loader.GameObjectHolder"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### cgf_client_common.prefab_loader.PrefabLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_PrefabLoader__startPrefabLoad", 
    "_cancelPrefabLoadRequests", 
    "_clearLoadingQueue", 
    "_destroy", 
    "_flushLoadingQueue", 
    "isReady", 
    "loadPrefab"
  ], 
  "bases": [
    "cgf_client_common.game_object_holder.GameObjectHolder"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### cgf_client_common.prefab_loader.PrefabLoader._PrefabLoader__startPrefabLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefab, go, vector, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### cgf_client_common.prefab_loader.PrefabLoader._cancelPrefabLoadRequests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Missions and Objectives

### cgf_client_common.prefab_loader.PrefabLoader._clearLoadingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### cgf_client_common.prefab_loader.PrefabLoader._destroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### cgf_client_common.prefab_loader.PrefabLoader._flushLoadingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Matchmaker and Matchmaking

### cgf_client_common.prefab_loader.PrefabLoader.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### cgf_client_common.prefab_loader.PrefabLoader.loadPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefab, go, vector, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

## Relationships

- cgf_client_common.prefab_loader.GameObjectHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_client_common.prefab_loader.GameObjectHolder - **DECLARES_METHOD** -> cgf_client_common.prefab_loader.GameObjectHolder._destroy (Runtime class dictionary)
- cgf_client_common.prefab_loader.GameObjectHolder - **DECLARES_PROPERTY** -> cgf_client_common.prefab_loader.GameObjectHolder.gameObject (Runtime property descriptor)
- cgf_client_common.prefab_loader.GameObjectHolder - **DECLARES_PROPERTY** -> cgf_client_common.prefab_loader.GameObjectHolder.spaceID (Runtime property descriptor)
- cgf_client_common.prefab_loader.GameObjectHolder - **DECLARES_METHOD** -> cgf_client_common.prefab_loader.GameObjectHolder._reset (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader - **INHERITS** -> cgf_client_common.game_object_holder.GameObjectHolder (Runtime class __bases__)
- cgf_client_common.prefab_loader.PrefabLoader - **DECLARES_METHOD** -> cgf_client_common.prefab_loader.PrefabLoader._cancelPrefabLoadRequests (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader - **DECLARES_METHOD** -> cgf_client_common.prefab_loader.PrefabLoader.isReady (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader - **DECLARES_METHOD** -> cgf_client_common.prefab_loader.PrefabLoader.loadPrefab (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader - **DECLARES_METHOD** -> cgf_client_common.prefab_loader.PrefabLoader._clearLoadingQueue (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader - **DECLARES_METHOD** -> cgf_client_common.prefab_loader.PrefabLoader._destroy (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader - **DECLARES_METHOD** -> cgf_client_common.prefab_loader.PrefabLoader._flushLoadingQueue (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader - **DECLARES_METHOD** -> cgf_client_common.prefab_loader.PrefabLoader._PrefabLoader__startPrefabLoad (Runtime class dictionary)
- cgf_client_common.prefab_loader - **IMPORTS** -> typing (Runtime module namespace reference)
- cgf_client_common.prefab_loader - **IMPORTS** -> CGF (Runtime module namespace reference)