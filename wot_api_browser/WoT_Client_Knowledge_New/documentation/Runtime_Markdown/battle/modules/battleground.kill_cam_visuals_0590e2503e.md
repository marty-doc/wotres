# battleground.kill_cam_visuals

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.kill_cam_visuals
- **Objects:** 42
- **Updated:** 2026-12-02 10:57:50

## Objects

### battleground.kill_cam_visuals

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/kill_cam_visuals.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "EffectsController", 
    "HighlightComponent", 
    "IBattleDynamicObjectsCache", 
    "ImpactZoneComponent", 
    "LINE_WIDTH", 
    "List", 
    "Math", 
    "_BOUND_MODELS_IMPACT_OFFSET", 
    "_DOTS_SPACING", 
    "_KillCamEffectDynObjects", 
    "_LENGTH_FACTOR", 
    "_UNSPOTTED_CONE_MAX_PITCH", 
    "_UNSPOTTED_CONE_RANDOM_OFFSET", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "division", 
    "logging", 
    "math", 
    "math_utils", 
    "partial", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.kill_cam_visuals.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.kill_cam_visuals.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.kill_cam_visuals.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.kill_cam_visuals.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.kill_cam_visuals.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### battleground.kill_cam_visuals.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.kill_cam_visuals.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.kill_cam_visuals.EffectsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_EffectsController__getLoadCallback", 
    "_EffectsController__removeEdgeDrawer", 
    "_EffectsController__removeGameObjects", 
    "_EffectsController__setTransformToGameObject", 
    "_EffectsController__spawnExplosionSphere", 
    "_EffectsController__spawnHitCone", 
    "_EffectsController__spawnImpactPoint", 
    "_EffectsController__spawnImpactZone", 
    "_EffectsController__spawnShellTrajectory", 
    "_EffectsController__spawnSpacedArmorImpactPoint", 
    "_EffectsController__spawnSpacedArmorLine", 
    "destroy", 
    "displayKillCamEffects", 
    "hideEdges"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController._EffectsController__getLoadCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController._EffectsController__removeEdgeDrawer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController._EffectsController__removeGameObjects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController._EffectsController__setTransformToGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pending, queue, scale, rotationYPR, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnExplosionSphere

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, radius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnHitCone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPosition, originPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnImpactPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnImpactZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, segments, vehicleAppearance, maxComponentIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Maps and Environment

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnShellTrajectory

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Ballistics and Shells, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnSpacedArmorImpactPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Armor and Protection, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController._EffectsController__spawnSpacedArmorLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, originPosition, hitPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Armor and Protection, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController.displayKillCamEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleAppearance, maxComponentIndex, hasProjectilePierced, hasNonPiercedDamage, isSPG, isSpotted, isShellHE, explosionRadius, trajectoryPoints, segments, impactPoint, isRicochet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.EffectsController.hideEdges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.kill_cam_visuals.HighlightComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "color", 
    "colorIndex", 
    "domain", 
    "drawerMode", 
    "editorTitle", 
    "group", 
    "groupName", 
    "overridenHighlightModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.kill_cam_visuals.IBattleDynamicObjectsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.kill_cam_visuals.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.kill_cam_visuals.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.kill_cam_visuals.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables

### battleground.kill_cam_visuals.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables

### battleground.kill_cam_visuals.ImpactZoneComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### battleground.kill_cam_visuals.LINE_WIDTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### battleground.kill_cam_visuals.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.kill_cam_visuals.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals.List"
}

**Additional Topics:** Equipment and Consumables

### battleground.kill_cam_visuals._BOUND_MODELS_IMPACT_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.025

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battleground.kill_cam_visuals._DOTS_SPACING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.06

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### battleground.kill_cam_visuals._KillCamEffectDynObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CONFIG_NAME", 
    "_ROOT_SECTION_NAME", 
    "_init"
  ], 
  "bases": [
    "dyn_objects_cache._FeatureDynObjects"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.kill_cam_visuals._KillCamEffectDynObjects._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.kill_cam_visuals._KillCamEffectDynObjects"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.kill_cam_visuals._LENGTH_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.08

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### battleground.kill_cam_visuals._UNSPOTTED_CONE_MAX_PITCH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1077

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### battleground.kill_cam_visuals._UNSPOTTED_CONE_RANDOM_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### battleground.kill_cam_visuals._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### battleground.kill_cam_visuals.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battleground.kill_cam_visuals.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.kill_cam_visuals.HighlightComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.kill_cam_visuals.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- battleground.kill_cam_visuals.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- battleground.kill_cam_visuals.List - **DECLARES_METHOD** -> battleground.kill_cam_visuals.List._gorg (Runtime class dictionary)
- battleground.kill_cam_visuals._KillCamEffectDynObjects - **INHERITS** -> dyn_objects_cache._FeatureDynObjects (Runtime class __bases__)
- battleground.kill_cam_visuals._KillCamEffectDynObjects - **DECLARES_METHOD** -> battleground.kill_cam_visuals._KillCamEffectDynObjects._init (Runtime class dictionary)
- battleground.kill_cam_visuals - **IMPORTS** -> Math (Runtime module namespace reference)
- battleground.kill_cam_visuals - **IMPORTS** -> math (Runtime module namespace reference)
- battleground.kill_cam_visuals.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battleground.kill_cam_visuals.CallbackDelayer - **DECLARES_METHOD** -> battleground.kill_cam_visuals.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battleground.kill_cam_visuals.CallbackDelayer - **DECLARES_METHOD** -> battleground.kill_cam_visuals.CallbackDelayer.delayCallback (Runtime class dictionary)
- battleground.kill_cam_visuals.CallbackDelayer - **DECLARES_METHOD** -> battleground.kill_cam_visuals.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battleground.kill_cam_visuals.CallbackDelayer - **DECLARES_METHOD** -> battleground.kill_cam_visuals.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battleground.kill_cam_visuals.CallbackDelayer - **DECLARES_METHOD** -> battleground.kill_cam_visuals.CallbackDelayer.destroy (Runtime class dictionary)
- battleground.kill_cam_visuals.CallbackDelayer - **DECLARES_METHOD** -> battleground.kill_cam_visuals.CallbackDelayer.stopCallback (Runtime class dictionary)
- battleground.kill_cam_visuals - **IMPORTS** -> logging (Runtime module namespace reference)
- battleground.kill_cam_visuals - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battleground.kill_cam_visuals.ImpactZoneComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.kill_cam_visuals - **IMPORTS** -> math_utils (Runtime module namespace reference)
- battleground.kill_cam_visuals - **IMPORTS** -> CGF (Runtime module namespace reference)
- battleground.kill_cam_visuals - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battleground.kill_cam_visuals.EffectsController - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController._EffectsController__getLoadCallback (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController._EffectsController__spawnShellTrajectory (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController._EffectsController__spawnHitCone (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController.displayKillCamEffects (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController._EffectsController__spawnImpactPoint (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController.hideEdges (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController._EffectsController__spawnExplosionSphere (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController._EffectsController__spawnSpacedArmorImpactPoint (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController._EffectsController__spawnSpacedArmorLine (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController._EffectsController__removeEdgeDrawer (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController._EffectsController__removeGameObjects (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController._EffectsController__spawnImpactZone (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController.destroy (Runtime class dictionary)
- battleground.kill_cam_visuals.EffectsController - **DECLARES_METHOD** -> battleground.kill_cam_visuals.EffectsController._EffectsController__setTransformToGameObject (Runtime class dictionary)
- battleground.kill_cam_visuals.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.kill_cam_visuals.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.kill_cam_visuals.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battleground.kill_cam_visuals.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.kill_cam_visuals.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battleground.kill_cam_visuals.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.kill_cam_visuals.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battleground.kill_cam_visuals.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.kill_cam_visuals.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battleground.kill_cam_visuals - **IMPORTS** -> typing (Runtime module namespace reference)
- battleground.kill_cam_visuals - **IMPORTS** -> BigWorld (Runtime module namespace reference)