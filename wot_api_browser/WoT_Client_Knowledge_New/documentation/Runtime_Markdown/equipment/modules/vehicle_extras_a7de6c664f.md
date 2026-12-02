# vehicle_extras

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicle_extras
- **Objects:** 89
- **Updated:** 2026-12-02 11:23:18

## Objects

### vehicle_extras

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_extras.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "AnimationSequence", 
    "BattleReplay", 
    "BigWorld", 
    "BlinkingLaserSight", 
    "CollisionFlags", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "DamageMarker", 
    "EffectsListPlayer", 
    "EntityExtra", 
    "IS_EDITOR", 
    "IS_UE_EDITOR", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_CURRENT_EXCEPTION", 
    "LaserSightMatrixProvider", 
    "MAIN_TRACK_PAIR_IDX", 
    "Math", 
    "NoneExtra", 
    "R", 
    "ShowShooting", 
    "ShowShootingMultiGun", 
    "TankmanHealth", 
    "TrackHealth", 
    "TrackWithinTrackHealth", 
    "VehicleSlots", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "division", 
    "findSlot", 
    "i18n", 
    "logging", 
    "lrange", 
    "makeCallbackWeak", 
    "material_kinds", 
    "partial", 
    "print_function", 
    "processVehicleMultiShot", 
    "processVehicleSingleShot", 
    "reload", 
    "resolveGunPrefabEffects", 
    "shot_event", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "wheelHealths"
  ]
}

**Additional Topics:** Vehicles

### vehicle_extras.BlinkingLaserSight

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_BlinkingLaserSight__onSequenceLoaded", 
    "_BlinkingLaserSight__stopAnimator", 
    "_BlinkingLaserSight__stopModel", 
    "_MAX_LASER_DISTANCE", 
    "_SEQUENCE_NAMES", 
    "_beamLength", 
    "_beamSeqs", 
    "_bindNode", 
    "_cleanup", 
    "_isEnabledBlinking", 
    "_newData", 
    "_readConfig", 
    "_shouldCollideTarget", 
    "_start", 
    "_update"
  ], 
  "bases": [
    "helpers.EntityExtra.EntityExtra"
  ]
}

**Additional Topics:** Vehicles

### vehicle_extras.BlinkingLaserSight._BlinkingLaserSight__onSequenceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (seqName, data, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.BlinkingLaserSight"
}

**Additional Topics:** Vehicles

### vehicle_extras.BlinkingLaserSight._BlinkingLaserSight__stopAnimator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.BlinkingLaserSight"
}

**Additional Topics:** Animation, Vehicles

### vehicle_extras.BlinkingLaserSight._BlinkingLaserSight__stopModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.BlinkingLaserSight"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_extras.BlinkingLaserSight._cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.BlinkingLaserSight"
}

**Additional Topics:** Vehicles

### vehicle_extras.BlinkingLaserSight._newData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.BlinkingLaserSight"
}

**Additional Topics:** Vehicles

### vehicle_extras.BlinkingLaserSight._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, containerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.BlinkingLaserSight"
}

**Additional Topics:** Resources and Configuration, Vehicles

### vehicle_extras.BlinkingLaserSight._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.BlinkingLaserSight"
}

**Additional Topics:** Vehicles

### vehicle_extras.BlinkingLaserSight._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.BlinkingLaserSight"
}

**Additional Topics:** Vehicles

### vehicle_extras.CollisionFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "TRIANGLE_BLENDED", 
    "TRIANGLE_CAMERANOCOLLIDE", 
    "TRIANGLE_COLLISIONFLAG_MASK", 
    "TRIANGLE_DOUBLESIDED", 
    "TRIANGLE_MATERIALKIND_MASK", 
    "TRIANGLE_MATERIALKIND_SHIFT", 
    "TRIANGLE_NOCOLLIDE", 
    "TRIANGLE_NOT_IN_BSP", 
    "TRIANGLE_PROJECTILENOCOLLIDE", 
    "TRIANGLE_TERRAIN", 
    "TRIANGLE_TRANSPARENT", 
    "TRIANGLE_WATER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### vehicle_extras.DEFAULT_GUN_INSTALLATION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### vehicle_extras.DamageMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getDeviceUserString", 
    "_getSounds", 
    "_readConfig", 
    "deviceUserString", 
    "isTankman", 
    "sounds"
  ], 
  "bases": [
    "helpers.EntityExtra.EntityExtra"
  ]
}

**Additional Topics:** Damage and Destruction, Battle Interface and HUD, Vehicles

### vehicle_extras.DamageMarker._getDeviceUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, containerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.DamageMarker"
}

**Additional Topics:** Damage and Destruction, Battle Interface and HUD, Vehicles

### vehicle_extras.DamageMarker._getSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.DamageMarker"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Battle Interface and HUD, Vehicles

### vehicle_extras.DamageMarker._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, containerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.DamageMarker"
}

**Additional Topics:** Damage and Destruction, Battle Interface and HUD, Resources and Configuration, Vehicles

### vehicle_extras.DamageMarker.isTankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_extras.DamageMarker"
}

**Additional Topics:** Vehicles, Damage and Destruction, Battle Interface and HUD

### vehicle_extras.EffectsListPlayer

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

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waitForKeyOff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.EffectsListPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.EffectsListPlayer.effectsList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_extras.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.EffectsListPlayer.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_extras.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.EffectsListPlayer.keyOff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.EffectsListPlayer.play

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.EffectsListPlayer.reattachTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.EffectsListPlayer.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.EntityExtra

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_cleanup", 
    "_newData", 
    "_raiseWrongConfig", 
    "_readConfig", 
    "_start", 
    "_update", 
    "index", 
    "isRunningFor", 
    "name", 
    "prerequisites", 
    "startFor", 
    "stop", 
    "stopFor", 
    "updateFor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Vehicles

### vehicle_extras.EntityExtra._cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Vehicles

### vehicle_extras.EntityExtra._newData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Vehicles

### vehicle_extras.EntityExtra._raiseWrongConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, containerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Resources and Configuration, Vehicles

### vehicle_extras.EntityExtra._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, containerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Resources and Configuration, Vehicles

### vehicle_extras.EntityExtra._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Vehicles

### vehicle_extras.EntityExtra._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Vehicles

### vehicle_extras.EntityExtra.isRunningFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Vehicles

### vehicle_extras.EntityExtra.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Vehicles

### vehicle_extras.EntityExtra.startFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Vehicles

### vehicle_extras.EntityExtra.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Vehicles

### vehicle_extras.EntityExtra.stopFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Vehicles

### vehicle_extras.EntityExtra.updateFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.EntityExtra"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Vehicles

### vehicle_extras.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### vehicle_extras.IS_UE_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### vehicle_extras.LOG_CODEPOINT_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicle_extras.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicle_extras.LaserSightMatrixProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LaserSightMatrixProvider__beamLength", 
    "_LaserSightMatrixProvider__beamMatrix", 
    "beamLength", 
    "beamMatrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### vehicle_extras.LaserSightMatrixProvider.beamLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_extras.LaserSightMatrixProvider"
}

**Additional Topics:** Vehicles

### vehicle_extras.LaserSightMatrixProvider.beamMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_extras.LaserSightMatrixProvider"
}

**Additional Topics:** Vehicles

### vehicle_extras.MAIN_TRACK_PAIR_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicle_extras.NoneExtra

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_start"
  ], 
  "bases": [
    "helpers.EntityExtra.EntityExtra"
  ]
}

**Additional Topics:** Vehicles

### vehicle_extras.NoneExtra._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.NoneExtra"
}

**Additional Topics:** Vehicles

### vehicle_extras.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Vehicles

### vehicle_extras.ShowShooting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ShowShooting__doRecoil", 
    "_ShowShooting__doShot", 
    "_ShowShooting__onComplete", 
    "_ShowShooting__postVehicleShotEvent", 
    "_cleanup", 
    "_doGroundWaveEffect", 
    "_start"
  ], 
  "bases": [
    "helpers.EntityExtra.EntityExtra"
  ]
}

**Additional Topics:** Vehicles

### vehicle_extras.ShowShooting._ShowShooting__doRecoil

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, gunModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.ShowShooting"
}

**Additional Topics:** Vehicles

### vehicle_extras.ShowShooting._ShowShooting__doShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.ShowShooting"
}

**Additional Topics:** Vehicles

### vehicle_extras.ShowShooting._ShowShooting__onComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.ShowShooting"
}

**Additional Topics:** Vehicles

### vehicle_extras.ShowShooting._ShowShooting__postVehicleShotEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, shellType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.ShowShooting"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicle_extras.ShowShooting._cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.ShowShooting"
}

**Additional Topics:** Vehicles

### vehicle_extras.ShowShooting._doGroundWaveEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.ShowShooting"
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.ShowShooting._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.ShowShooting"
}

**Additional Topics:** Vehicles

### vehicle_extras.ShowShootingMultiGun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SHOT_ALL_GUNS", 
    "_ShowShootingMultiGun__doGunEffect", 
    "_ShowShootingMultiGun__doRecoil", 
    "_ShowShootingMultiGun__doShot", 
    "_cleanup", 
    "_start"
  ], 
  "bases": [
    "vehicle_extras.ShowShooting"
  ]
}

**Additional Topics:** Vehicles

### vehicle_extras.ShowShootingMultiGun._ShowShootingMultiGun__doGunEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, gunIndexes, isLastEffect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.ShowShootingMultiGun"
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.ShowShootingMultiGun._ShowShootingMultiGun__doRecoil

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.ShowShootingMultiGun"
}

**Additional Topics:** Vehicles

### vehicle_extras.ShowShootingMultiGun._ShowShootingMultiGun__doShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.ShowShootingMultiGun"
}

**Additional Topics:** Vehicles

### vehicle_extras.ShowShootingMultiGun._cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.ShowShootingMultiGun"
}

**Additional Topics:** Vehicles

### vehicle_extras.ShowShootingMultiGun._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.ShowShootingMultiGun"
}

**Additional Topics:** Vehicles

### vehicle_extras.TankmanHealth

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isTankman"
  ], 
  "bases": [
    "vehicle_extras.DamageMarker"
  ]
}

**Additional Topics:** Vehicles, Damage and Destruction

### vehicle_extras.TankmanHealth.isTankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_extras.TankmanHealth"
}

**Additional Topics:** Vehicles, Damage and Destruction

### vehicle_extras.TrackHealth

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TrackHealth__isLeft", 
    "_cleanup", 
    "_getDeviceUserString", 
    "_readConfig", 
    "_start", 
    "_trackPairIndex"
  ], 
  "bases": [
    "vehicle_extras.DamageMarker"
  ]
}

**Additional Topics:** Damage and Destruction, Vehicles, Vehicle Physics and Movement

### vehicle_extras.TrackHealth._cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.TrackHealth"
}

**Additional Topics:** Damage and Destruction, Vehicles, Vehicle Physics and Movement

### vehicle_extras.TrackHealth._getDeviceUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.TrackHealth"
}

**Additional Topics:** Damage and Destruction, Vehicles, Vehicle Physics and Movement

### vehicle_extras.TrackHealth._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, containerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.TrackHealth"
}

**Additional Topics:** Damage and Destruction, Resources and Configuration, Vehicles, Vehicle Physics and Movement

### vehicle_extras.TrackHealth._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.TrackHealth"
}

**Additional Topics:** Damage and Destruction, Vehicles, Vehicle Physics and Movement

### vehicle_extras.TrackWithinTrackHealth

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDeviceUserString"
  ], 
  "bases": [
    "vehicle_extras.TrackHealth"
  ]
}

**Additional Topics:** Damage and Destruction, Vehicles, Vehicle Physics and Movement

### vehicle_extras.TrackWithinTrackHealth._getDeviceUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.TrackWithinTrackHealth"
}

**Additional Topics:** Damage and Destruction, Vehicles, Vehicle Physics and Movement

### vehicle_extras.VehicleSlots

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CHASSIS", 
    "GUN", 
    "GUN_COLLISION", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL", 
    "TURRET", 
    "TURRET_COLLISION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Vehicles

### vehicle_extras.VehicleSlots._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_extras.VehicleSlots"
}

**Additional Topics:** Vehicles

### vehicle_extras._logger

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

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicle_extras.findSlot

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

findSlot(arg0: cgf::GameObject, arg1: unicode) -> cgf::GameObject

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Vehicles

### vehicle_extras.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Vehicles

### vehicle_extras.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicle_extras.partial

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

**Additional Topics:** Vehicles

### vehicle_extras.processVehicleMultiShot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, gunInstallationSlot, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_extras.processVehicleSingleShot

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_extras.reload

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_extras.resolveGunPrefabEffects

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunPrefabEffects)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Vehicles

### vehicle_extras.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### vehicle_extras.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### vehicle_extras.wheelHealths

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, index, containerName, dataSection, vehType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Vehicles

## Relationships

- vehicle_extras.ShowShooting - **INHERITS** -> helpers.EntityExtra.EntityExtra (Runtime class __bases__)
- vehicle_extras.ShowShooting - **DECLARES_METHOD** -> vehicle_extras.ShowShooting._ShowShooting__doRecoil (Runtime class dictionary)
- vehicle_extras.ShowShooting - **DECLARES_METHOD** -> vehicle_extras.ShowShooting._doGroundWaveEffect (Runtime class dictionary)
- vehicle_extras.ShowShooting - **DECLARES_METHOD** -> vehicle_extras.ShowShooting._cleanup (Runtime class dictionary)
- vehicle_extras.ShowShooting - **DECLARES_METHOD** -> vehicle_extras.ShowShooting._ShowShooting__doShot (Runtime class dictionary)
- vehicle_extras.ShowShooting - **DECLARES_METHOD** -> vehicle_extras.ShowShooting._start (Runtime class dictionary)
- vehicle_extras.ShowShooting - **DECLARES_METHOD** -> vehicle_extras.ShowShooting._ShowShooting__postVehicleShotEvent (Runtime class dictionary)
- vehicle_extras.ShowShooting - **DECLARES_METHOD** -> vehicle_extras.ShowShooting._ShowShooting__onComplete (Runtime class dictionary)
- vehicle_extras.TrackHealth - **INHERITS** -> vehicle_extras.DamageMarker (Runtime class __bases__)
- vehicle_extras.TrackHealth - **DECLARES_METHOD** -> vehicle_extras.TrackHealth._cleanup (Runtime class dictionary)
- vehicle_extras.TrackHealth - **DECLARES_METHOD** -> vehicle_extras.TrackHealth._start (Runtime class dictionary)
- vehicle_extras.TrackHealth - **DECLARES_METHOD** -> vehicle_extras.TrackHealth._readConfig (Runtime class dictionary)
- vehicle_extras.TrackHealth - **DECLARES_METHOD** -> vehicle_extras.TrackHealth._getDeviceUserString (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight - **INHERITS** -> helpers.EntityExtra.EntityExtra (Runtime class __bases__)
- vehicle_extras.BlinkingLaserSight - **DECLARES_METHOD** -> vehicle_extras.BlinkingLaserSight._newData (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight - **DECLARES_METHOD** -> vehicle_extras.BlinkingLaserSight._BlinkingLaserSight__onSequenceLoaded (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight - **DECLARES_METHOD** -> vehicle_extras.BlinkingLaserSight._cleanup (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight - **DECLARES_METHOD** -> vehicle_extras.BlinkingLaserSight._update (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight - **DECLARES_METHOD** -> vehicle_extras.BlinkingLaserSight._BlinkingLaserSight__stopAnimator (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight - **DECLARES_METHOD** -> vehicle_extras.BlinkingLaserSight._BlinkingLaserSight__stopModel (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight - **DECLARES_METHOD** -> vehicle_extras.BlinkingLaserSight._start (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight - **DECLARES_METHOD** -> vehicle_extras.BlinkingLaserSight._readConfig (Runtime class dictionary)
- vehicle_extras.VehicleSlots - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicle_extras.VehicleSlots - **DECLARES_METHOD** -> vehicle_extras.VehicleSlots._member_type_ (Runtime class dictionary)
- vehicle_extras - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- vehicle_extras.EffectsListPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_extras.EffectsListPlayer - **DECLARES_METHOD** -> vehicle_extras.EffectsListPlayer.reattachTo (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer - **DECLARES_METHOD** -> vehicle_extras.EffectsListPlayer.play (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer - **DECLARES_METHOD** -> vehicle_extras.EffectsListPlayer.clear (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer - **DECLARES_METHOD** -> vehicle_extras.EffectsListPlayer.stop (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer - **DECLARES_PROPERTY** -> vehicle_extras.EffectsListPlayer.effectsList (Runtime property descriptor)
- vehicle_extras.EffectsListPlayer - **DECLARES_METHOD** -> vehicle_extras.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer - **DECLARES_METHOD** -> vehicle_extras.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer - **DECLARES_METHOD** -> vehicle_extras.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer - **DECLARES_METHOD** -> vehicle_extras.EffectsListPlayer.keyOff (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer - **DECLARES_PROPERTY** -> vehicle_extras.EffectsListPlayer.isPlaying (Runtime property descriptor)
- vehicle_extras.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_extras.NoneExtra - **INHERITS** -> helpers.EntityExtra.EntityExtra (Runtime class __bases__)
- vehicle_extras.NoneExtra - **DECLARES_METHOD** -> vehicle_extras.NoneExtra._start (Runtime class dictionary)
- vehicle_extras - **IMPORTS** -> Math (Runtime module namespace reference)
- vehicle_extras.CollisionFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_extras.TankmanHealth - **INHERITS** -> vehicle_extras.DamageMarker (Runtime class __bases__)
- vehicle_extras.TankmanHealth - **DECLARES_PROPERTY** -> vehicle_extras.TankmanHealth.isTankman (Runtime property descriptor)
- vehicle_extras - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_extras - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_extras.LaserSightMatrixProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_extras.LaserSightMatrixProvider - **DECLARES_PROPERTY** -> vehicle_extras.LaserSightMatrixProvider.beamMatrix (Runtime property descriptor)
- vehicle_extras.LaserSightMatrixProvider - **DECLARES_PROPERTY** -> vehicle_extras.LaserSightMatrixProvider.beamLength (Runtime property descriptor)
- vehicle_extras - **IMPORTS** -> material_kinds (Runtime module namespace reference)
- vehicle_extras - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicle_extras.EntityExtra - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_extras.EntityExtra - **DECLARES_METHOD** -> vehicle_extras.EntityExtra._update (Runtime class dictionary)
- vehicle_extras.EntityExtra - **DECLARES_METHOD** -> vehicle_extras.EntityExtra._raiseWrongConfig (Runtime class dictionary)
- vehicle_extras.EntityExtra - **DECLARES_METHOD** -> vehicle_extras.EntityExtra.prerequisites (Runtime class dictionary)
- vehicle_extras.EntityExtra - **DECLARES_METHOD** -> vehicle_extras.EntityExtra.stopFor (Runtime class dictionary)
- vehicle_extras.EntityExtra - **DECLARES_METHOD** -> vehicle_extras.EntityExtra.stop (Runtime class dictionary)
- vehicle_extras.EntityExtra - **DECLARES_METHOD** -> vehicle_extras.EntityExtra._cleanup (Runtime class dictionary)
- vehicle_extras.EntityExtra - **DECLARES_METHOD** -> vehicle_extras.EntityExtra.updateFor (Runtime class dictionary)
- vehicle_extras.EntityExtra - **DECLARES_METHOD** -> vehicle_extras.EntityExtra._start (Runtime class dictionary)
- vehicle_extras.EntityExtra - **DECLARES_METHOD** -> vehicle_extras.EntityExtra.startFor (Runtime class dictionary)
- vehicle_extras.EntityExtra - **DECLARES_METHOD** -> vehicle_extras.EntityExtra.isRunningFor (Runtime class dictionary)
- vehicle_extras.EntityExtra - **DECLARES_METHOD** -> vehicle_extras.EntityExtra._newData (Runtime class dictionary)
- vehicle_extras.EntityExtra - **DECLARES_METHOD** -> vehicle_extras.EntityExtra._readConfig (Runtime class dictionary)
- vehicle_extras - **IMPORTS** -> cgf_events.shot_event (Runtime module namespace reference)
- vehicle_extras - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- vehicle_extras.DamageMarker - **INHERITS** -> helpers.EntityExtra.EntityExtra (Runtime class __bases__)
- vehicle_extras.DamageMarker - **DECLARES_METHOD** -> vehicle_extras.DamageMarker._getDeviceUserString (Runtime class dictionary)
- vehicle_extras.DamageMarker - **DECLARES_PROPERTY** -> vehicle_extras.DamageMarker.isTankman (Runtime property descriptor)
- vehicle_extras.DamageMarker - **DECLARES_METHOD** -> vehicle_extras.DamageMarker._readConfig (Runtime class dictionary)
- vehicle_extras.DamageMarker - **DECLARES_METHOD** -> vehicle_extras.DamageMarker._getSounds (Runtime class dictionary)
- vehicle_extras - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- vehicle_extras - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- vehicle_extras.ShowShootingMultiGun - **INHERITS** -> vehicle_extras.ShowShooting (Runtime class __bases__)
- vehicle_extras.ShowShootingMultiGun - **DECLARES_METHOD** -> vehicle_extras.ShowShootingMultiGun._cleanup (Runtime class dictionary)
- vehicle_extras.ShowShootingMultiGun - **DECLARES_METHOD** -> vehicle_extras.ShowShootingMultiGun._ShowShootingMultiGun__doShot (Runtime class dictionary)
- vehicle_extras.ShowShootingMultiGun - **DECLARES_METHOD** -> vehicle_extras.ShowShootingMultiGun._ShowShootingMultiGun__doGunEffect (Runtime class dictionary)
- vehicle_extras.ShowShootingMultiGun - **DECLARES_METHOD** -> vehicle_extras.ShowShootingMultiGun._start (Runtime class dictionary)
- vehicle_extras.ShowShootingMultiGun - **DECLARES_METHOD** -> vehicle_extras.ShowShootingMultiGun._ShowShootingMultiGun__doRecoil (Runtime class dictionary)
- vehicle_extras - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_extras - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- vehicle_extras.TrackWithinTrackHealth - **INHERITS** -> vehicle_extras.TrackHealth (Runtime class __bases__)
- vehicle_extras.TrackWithinTrackHealth - **DECLARES_METHOD** -> vehicle_extras.TrackWithinTrackHealth._getDeviceUserString (Runtime class dictionary)