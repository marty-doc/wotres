# ProjectileMover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/ProjectileMover
- **Objects:** 34
- **Updated:** 2026-12-02 10:57:02

## Objects

### ProjectileMover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ProjectileMover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CTRL_MODE_NAME", 
    "ColliderTypes", 
    "EntityCollisionData", 
    "FlockManager", 
    "INVALID_EFFECT_INDEX", 
    "Math", 
    "ProjectileMover", 
    "TRIGGER_TYPE", 
    "TankPartNames", 
    "TrajectoryDrawer", 
    "TriggersManager", 
    "absolute_import", 
    "collideDynamic", 
    "collideDynamicAndStatic", 
    "collideVehiclesAndStaticScene", 
    "constants", 
    "gEffectsDisabled", 
    "game_events", 
    "helpers", 
    "ownVehicleGunShotPositionGetter"
  ]
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### ProjectileMover.ColliderTypes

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

**Additional Topics:** Equipment and Consumables

### ProjectileMover.EntityCollisionData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EntityCollisionData__isVehicle", 
    "armor", 
    "entity", 
    "hitAngleCos", 
    "isVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### ProjectileMover.EntityCollisionData.isVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.EntityCollisionData"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### ProjectileMover.INVALID_EFFECT_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

255

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### ProjectileMover.ProjectileMover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ProjectileMover__AUTO_SCALE_DISTANCE", 
    "_ProjectileMover__PROJECTILE_HIDING_TIME", 
    "_ProjectileMover__PROJECTILE_TIME_AFTER_DEATH", 
    "_ProjectileMover__START_POINT_MAX_DIFF", 
    "_ProjectileMover__addExplosionEffect", 
    "_ProjectileMover__addWaterRipples", 
    "_ProjectileMover__delProjectile", 
    "_ProjectileMover__deleteProjectile", 
    "_ProjectileMover__killProjectile", 
    "_ProjectileMover__notifyProjectileHit", 
    "_ProjectileMover__onCameraChanged", 
    "add", 
    "destroy", 
    "explode", 
    "hide", 
    "hold", 
    "setPause", 
    "setSpaceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.ProjectileMover._ProjectileMover__addExplosionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, proj, velocityDir, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### ProjectileMover.ProjectileMover._ProjectileMover__addWaterRipples

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, rippleDiameter, ripplesLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### ProjectileMover.ProjectileMover._ProjectileMover__delProjectile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.ProjectileMover._ProjectileMover__deleteProjectile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.ProjectileMover._ProjectileMover__killProjectile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, position, impactVelDir, velocity, deathType, explode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.ProjectileMover._ProjectileMover__notifyProjectileHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPosition, proj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### ProjectileMover.ProjectileMover._ProjectileMover__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### ProjectileMover.ProjectileMover.add

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.ProjectileMover.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### ProjectileMover.ProjectileMover.explode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, effectsDescr, prefabEffIndex, effectMaterial, shellType, caliber, endPoint, velocityDir, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.ProjectileMover.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.ProjectileMover.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.ProjectileMover.setPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.ProjectileMover.setSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.ProjectileMover"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### ProjectileMover.TRIGGER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ProjectileMover.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.TankPartNames"
}

**Additional Topics:** Equipment and Consumables, Vehicles, XML and Game Configuration

### ProjectileMover.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.TankPartNames"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ProjectileMover.TrajectoryDrawer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_TrajectoryDrawer__impl", 
    "addProjectile", 
    "destroy", 
    "removeProjectile"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.TrajectoryDrawer.addProjectile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, attackerID, startPoint, velocity, gravity, maxDistance, isOwnShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.TrajectoryDrawer"
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.TrajectoryDrawer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.TrajectoryDrawer"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### ProjectileMover.TrajectoryDrawer.removeProjectile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProjectileMover.TrajectoryDrawer"
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.collideDynamic

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.collideDynamicAndStatic

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ProjectileMover.collideVehiclesAndStaticScene

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ProjectileMover.gEffectsDisabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### ProjectileMover.ownVehicleGunShotPositionGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- ProjectileMover.TrajectoryDrawer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ProjectileMover.TrajectoryDrawer - **DECLARES_METHOD** -> ProjectileMover.TrajectoryDrawer.removeProjectile (Runtime class dictionary)
- ProjectileMover.TrajectoryDrawer - **DECLARES_METHOD** -> ProjectileMover.TrajectoryDrawer.destroy (Runtime class dictionary)
- ProjectileMover.TrajectoryDrawer - **DECLARES_METHOD** -> ProjectileMover.TrajectoryDrawer.addProjectile (Runtime class dictionary)
- ProjectileMover.TRIGGER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ProjectileMover - **IMPORTS** -> cgf_modules.game_events (Runtime module namespace reference)
- ProjectileMover.EntityCollisionData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ProjectileMover.EntityCollisionData - **DECLARES_METHOD** -> ProjectileMover.EntityCollisionData.isVehicle (Runtime class dictionary)
- ProjectileMover.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ProjectileMover - **IMPORTS** -> CGF (Runtime module namespace reference)
- ProjectileMover - **IMPORTS** -> Math (Runtime module namespace reference)
- ProjectileMover - **IMPORTS** -> FlockManager (Runtime module namespace reference)
- ProjectileMover.ColliderTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ProjectileMover - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- ProjectileMover - **IMPORTS** -> helpers (Runtime module namespace reference)
- ProjectileMover - **IMPORTS** -> constants (Runtime module namespace reference)
- ProjectileMover.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ProjectileMover.TankPartNames - **DECLARES_METHOD** -> ProjectileMover.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- ProjectileMover.TankPartNames - **DECLARES_METHOD** -> ProjectileMover.TankPartNames.getIdx (Runtime class dictionary)
- ProjectileMover - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- ProjectileMover.ProjectileMover - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover.setPause (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover._ProjectileMover__notifyProjectileHit (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover._ProjectileMover__killProjectile (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover._ProjectileMover__addExplosionEffect (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover.destroy (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover._ProjectileMover__addWaterRipples (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover._ProjectileMover__onCameraChanged (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover._ProjectileMover__delProjectile (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover.setSpaceID (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover.hide (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover.explode (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover.add (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover._ProjectileMover__deleteProjectile (Runtime class dictionary)
- ProjectileMover.ProjectileMover - **DECLARES_METHOD** -> ProjectileMover.ProjectileMover.hold (Runtime class dictionary)