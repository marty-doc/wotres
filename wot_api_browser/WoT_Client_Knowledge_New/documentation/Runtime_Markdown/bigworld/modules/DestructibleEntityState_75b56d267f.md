# DestructibleEntityState

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/DestructibleEntityState
- **Objects:** 51
- **Updated:** 2026-12-02 10:56:49

## Objects

### DestructibleEntityState

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/DestructibleEntityState.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ASSEMBLER_NAME_SUFFIXES", 
    "BigWorld", 
    "CGF", 
    "COLLISION_SEGMENT_LENGTH", 
    "ColliderTypes", 
    "DestructibleEntityState", 
    "DestructibleEntityStatesSystem", 
    "DestructibleStickers", 
    "EffectsListPlayer", 
    "GameObjectHolder", 
    "GenericComponents", 
    "Math", 
    "PART_PROPERTIES", 
    "absolute_import", 
    "destructible_entities", 
    "effectsFromSection", 
    "helpers", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.ASSEMBLER_NAME_SUFFIXES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PHYSICS", 
    "VISUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.COLLISION_SEGMENT_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.ColliderTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DestructibleEntityStateComponent", 
    "_DestructibleEntityState__playEffect", 
    "_DestructibleEntityState__stopEffect", 
    "activate", 
    "collideAllWorld", 
    "damageStickers", 
    "deactivate", 
    "destroy", 
    "guiNode", 
    "isDestructibleComponent", 
    "isTriggered", 
    "name", 
    "onActivate", 
    "onResourcesLoaded", 
    "prereqs", 
    "reduceSegmentLength", 
    "setParent"
  ], 
  "bases": [
    "cgf_client_common.game_object_holder.GameObjectHolder"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState.DestructibleEntityStateComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### DestructibleEntityState.DestructibleEntityState._DestructibleEntityState__playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState._DestructibleEntityState__stopEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState.collideAllWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState.damageStickers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntityState.DestructibleEntityState.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState.guiNode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, XML and Game Configuration

### DestructibleEntityState.DestructibleEntityState.isDestructibleComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### DestructibleEntityState.DestructibleEntityState.isTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState.onActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState.onResourcesLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState.prereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState.reduceSegmentLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitCompIndx, segStart, segEnd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityState.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.DestructibleEntityStatesSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Activate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### DestructibleEntityState.DestructibleEntityStatesSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleEntityStatesSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### DestructibleEntityState.DestructibleStickers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_DestructibleStickers__LOD_DISTANCE", 
    "_DestructibleStickers__addLegacyDamageSticker", 
    "_DestructibleStickers__addParametrizedDamageSticker", 
    "_DestructibleStickers__delLegacyDamageSticker", 
    "addDamageSticker", 
    "delDamageSticker", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntityState.DestructibleStickers._DestructibleStickers__addLegacyDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, stickerID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntityState.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, prefabEffIndex, hitType, data, collisionComponent, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntityState.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, damageSticker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntityState.DestructibleStickers.addDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntityState.DestructibleStickers.delDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntityState.DestructibleStickers.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntityState.EffectsListPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_EffectsListPlayer__getKeyPointIdx", 
    "_EffectsListPlayer__isNeedToPlay", 
    "_EffectsListPlayer__playKeyPoint", 
    "activeEffects", 
    "clear", 
    "clearInProgress", 
    "effectsList", 
    "isPlaying", 
    "keyOff", 
    "play", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waitForKeyOff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.EffectsListPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.EffectsListPlayer.effectsList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.EffectsListPlayer.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.EffectsListPlayer.keyOff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.EffectsListPlayer.play

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.EffectsListPlayer.reattachTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.EffectsListPlayer.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntityState.GameObjectHolder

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.GameObjectHolder._destroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.GameObjectHolder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntityState.GameObjectHolder._reset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntityState.GameObjectHolder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.GameObjectHolder.gameObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.GameObjectHolder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.GameObjectHolder.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntityState.GameObjectHolder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.PART_PROPERTIES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGHLIGHTABLE", 
    "HIGHLIGHTBYVISUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntityState.effectsFromSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Resources and Configuration

### DestructibleEntityState.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### DestructibleEntityState.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- DestructibleEntityState.DestructibleEntityStatesSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- DestructibleEntityState.DestructibleEntityStatesSystem - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityStatesSystem.update (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **INHERITS** -> cgf_client_common.game_object_holder.GameObjectHolder (Runtime class __bases__)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState.activate (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState.onResourcesLoaded (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState.prereqs (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState.onActivate (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState.isTriggered (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_PROPERTY** -> DestructibleEntityState.DestructibleEntityState.damageStickers (Runtime property descriptor)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState.DestructibleEntityStateComponent (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState.isDestructibleComponent (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState._DestructibleEntityState__stopEffect (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_PROPERTY** -> DestructibleEntityState.DestructibleEntityState.name (Runtime property descriptor)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState.collideAllWorld (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState.deactivate (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState.setParent (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState.reduceSegmentLength (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState._DestructibleEntityState__playEffect (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleEntityState.destroy (Runtime class dictionary)
- DestructibleEntityState.DestructibleEntityState - **DECLARES_PROPERTY** -> DestructibleEntityState.DestructibleEntityState.guiNode (Runtime property descriptor)
- DestructibleEntityState.GameObjectHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DestructibleEntityState.GameObjectHolder - **DECLARES_METHOD** -> DestructibleEntityState.GameObjectHolder._destroy (Runtime class dictionary)
- DestructibleEntityState.GameObjectHolder - **DECLARES_PROPERTY** -> DestructibleEntityState.GameObjectHolder.gameObject (Runtime property descriptor)
- DestructibleEntityState.GameObjectHolder - **DECLARES_PROPERTY** -> DestructibleEntityState.GameObjectHolder.spaceID (Runtime property descriptor)
- DestructibleEntityState.GameObjectHolder - **DECLARES_METHOD** -> DestructibleEntityState.GameObjectHolder._reset (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DestructibleEntityState.EffectsListPlayer - **DECLARES_METHOD** -> DestructibleEntityState.EffectsListPlayer.reattachTo (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer - **DECLARES_METHOD** -> DestructibleEntityState.EffectsListPlayer.play (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer - **DECLARES_METHOD** -> DestructibleEntityState.EffectsListPlayer.clear (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer - **DECLARES_METHOD** -> DestructibleEntityState.EffectsListPlayer.stop (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer - **DECLARES_PROPERTY** -> DestructibleEntityState.EffectsListPlayer.effectsList (Runtime property descriptor)
- DestructibleEntityState.EffectsListPlayer - **DECLARES_METHOD** -> DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer - **DECLARES_METHOD** -> DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer - **DECLARES_METHOD** -> DestructibleEntityState.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer - **DECLARES_METHOD** -> DestructibleEntityState.EffectsListPlayer.keyOff (Runtime class dictionary)
- DestructibleEntityState.EffectsListPlayer - **DECLARES_PROPERTY** -> DestructibleEntityState.EffectsListPlayer.isPlaying (Runtime property descriptor)
- DestructibleEntityState - **IMPORTS** -> CGF (Runtime module namespace reference)
- DestructibleEntityState - **IMPORTS** -> Math (Runtime module namespace reference)
- DestructibleEntityState.PART_PROPERTIES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DestructibleEntityState.ASSEMBLER_NAME_SUFFIXES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DestructibleEntityState - **IMPORTS** -> destructible_entities (Runtime module namespace reference)
- DestructibleEntityState.ColliderTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DestructibleEntityState - **IMPORTS** -> helpers (Runtime module namespace reference)
- DestructibleEntityState.DestructibleStickers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DestructibleEntityState.DestructibleStickers - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker (Runtime class dictionary)
- DestructibleEntityState.DestructibleStickers - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker (Runtime class dictionary)
- DestructibleEntityState.DestructibleStickers - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleStickers.delDamageSticker (Runtime class dictionary)
- DestructibleEntityState.DestructibleStickers - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleStickers.destroy (Runtime class dictionary)
- DestructibleEntityState.DestructibleStickers - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleStickers._DestructibleStickers__addLegacyDamageSticker (Runtime class dictionary)
- DestructibleEntityState.DestructibleStickers - **DECLARES_METHOD** -> DestructibleEntityState.DestructibleStickers.addDamageSticker (Runtime class dictionary)
- DestructibleEntityState - **IMPORTS** -> typing (Runtime module namespace reference)
- DestructibleEntityState - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- DestructibleEntityState - **IMPORTS** -> BigWorld (Runtime module namespace reference)