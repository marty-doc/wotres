# grinch.cgf.sound_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.cgf.sound_helpers
- **Objects:** 199
- **Updated:** 2026-12-02 11:00:12

## Objects

### grinch.cgf.sound_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/sound_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "IS_CLIENT", 
    "Matrix", 
    "SoundGroups", 
    "Vehicle", 
    "WWISE", 
    "_getVehicleSoundComponent", 
    "_logger", 
    "absolute_import", 
    "createSoundObject", 
    "findFirst", 
    "get3DSound", 
    "getEventInfo", 
    "getPlayerVehicle", 
    "getPlayerVehicleDistToGO", 
    "getSoundObject", 
    "getVehicle", 
    "hasVehicleSound", 
    "isPlayerTeam", 
    "isPlayerVehicle", 
    "logging", 
    "play2d", 
    "play3d", 
    "playNotification", 
    "playSoundPos", 
    "playVehiclePart", 
    "playVehicleSound", 
    "setRTCP", 
    "setState"
  ]
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Sound and Audio, Client-Server Communication

### grinch.cgf.sound_helpers.Matrix

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### grinch.cgf.sound_helpers.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio, Localization and Text

### grinch.cgf.sound_helpers.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio, User Interface

### grinch.cgf.sound_helpers.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio, BigWorld Engine, Entities and Components

### grinch.cgf.sound_helpers.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio, Localization and Text

### grinch.cgf.sound_helpers.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio, Localization and Text

### grinch.cgf.sound_helpers.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Matrix"
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 154, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Timers and Scheduling, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicle Customization, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicle Customization, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicle Customization, Entities and Components, User Interface

### grinch.cgf.sound_helpers.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Vehicles, Sound and Audio

### grinch.cgf.sound_helpers.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicle Customization, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Timers and Scheduling, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Visual Effects, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Visual Effects, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles, Vehicle Physics and Movement

### grinch.cgf.sound_helpers.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles, Vehicle Physics and Movement

### grinch.cgf.sound_helpers.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Camera and View, Vehicles

### grinch.cgf.sound_helpers.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Vehicles

### grinch.cgf.sound_helpers.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Battle Logic, Vehicles

### grinch.cgf.sound_helpers.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Vehicles

### grinch.cgf.sound_helpers.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Camera and View, Vehicles

### grinch.cgf.sound_helpers.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Localization and Text, Vehicles

### grinch.cgf.sound_helpers.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Turrets and Guns, Vehicles

### grinch.cgf.sound_helpers.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Vehicles

### grinch.cgf.sound_helpers.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Events and Handlers, Vehicles

### grinch.cgf.sound_helpers.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Localization and Text, Vehicles

### grinch.cgf.sound_helpers.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

### grinch.cgf.sound_helpers.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Vehicles

### grinch.cgf.sound_helpers.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles, Vehicle Physics and Movement

### grinch.cgf.sound_helpers.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Vehicles

### grinch.cgf.sound_helpers.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Localization and Text, Vehicles

### grinch.cgf.sound_helpers.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles, Vehicle Physics and Movement

### grinch.cgf.sound_helpers.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### grinch.cgf.sound_helpers.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles, Vehicle Physics and Movement

### grinch.cgf.sound_helpers.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Turrets and Guns, Vehicles

### grinch.cgf.sound_helpers.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Turrets and Guns, Vehicles

### grinch.cgf.sound_helpers.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Turrets and Guns, Vehicles

### grinch.cgf.sound_helpers.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Vehicles

### grinch.cgf.sound_helpers.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Events and Handlers, Controls and Input, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Visual Effects, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, User Interface

### grinch.cgf.sound_helpers.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Vehicles

### grinch.cgf.sound_helpers.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Camera and View, Vehicles

### grinch.cgf.sound_helpers.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Timers and Scheduling, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Visual Effects, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles, Vehicle Physics and Movement

### grinch.cgf.sound_helpers.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Events and Handlers, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Camera and View, Client-Server Communication, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Progression and Economy, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Visual Effects, Vehicles

### grinch.cgf.sound_helpers.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Visual Effects, Vehicles

### grinch.cgf.sound_helpers.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Visual Effects, Vehicles

### grinch.cgf.sound_helpers.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Vehicles

### grinch.cgf.sound_helpers.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Visual Effects, Vehicles

### grinch.cgf.sound_helpers.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Visual Effects, Vehicles

### grinch.cgf.sound_helpers.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Visual Effects, Vehicles

### grinch.cgf.sound_helpers.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles, Vehicle Physics and Movement

### grinch.cgf.sound_helpers.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_helpers.Vehicle"
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers._getVehicleSoundComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Vehicles

### grinch.cgf.sound_helpers._logger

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

**Additional Topics:** Sound and Audio, Logging and Diagnostics

### grinch.cgf.sound_helpers.createSoundObject

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundObjectName, position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.get3DSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundObjectName, soundEventName, pos)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.getEventInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName, param)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Events and Handlers

### grinch.cgf.sound_helpers.getPlayerVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.getPlayerVehicleDistToGO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.getSoundObject

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sound)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.getVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (go, spaceID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.hasVehicleSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.isPlayerTeam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.isPlayerVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.play2d

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.play3d

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundName, go, spaceID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.playNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (notificationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Social Features and Communication

### grinch.cgf.sound_helpers.playSoundPos

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundName, position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.playVehiclePart

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundName, vehicle, partIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.playVehicleSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Vehicles

### grinch.cgf.sound_helpers.setRTCP

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio

### grinch.cgf.sound_helpers.setState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio

## Relationships

- grinch.cgf.sound_helpers.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.preMultiply (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.perspectiveProjection (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.set (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.get (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.applyVector (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.setElement (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.setScale (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.applyToAxis (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.postMultiply (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.lookAt (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.invertOrthonormal (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Matrix.pitch (Runtime property descriptor)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Matrix.translation (Runtime property descriptor)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Matrix.yaw (Runtime property descriptor)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.setRotateY (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.setRotateX (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.setTranslate (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.setRotateZ (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.applyToOrigin (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.orthogonalProjection (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Matrix.scale (Runtime property descriptor)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.applyV4Point (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.getElement (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.setRotateYPR (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Matrix.roll (Runtime property descriptor)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.invert (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Matrix.determinant (Runtime property descriptor)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.setZero (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.applyPoint (Runtime class dictionary)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Matrix.isMirrored (Runtime property descriptor)
- grinch.cgf.sound_helpers.Matrix - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Matrix.setIdentity (Runtime class dictionary)
- grinch.cgf.sound_helpers - **IMPORTS** -> WWISE (Runtime module namespace reference)
- grinch.cgf.sound_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.cgf.sound_helpers.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- grinch.cgf.sound_helpers.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- grinch.cgf.sound_helpers.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_remoteCamera (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.show (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.stopGUIVisual (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.hasSpeedometer (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.showDamageFromShot (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.resetProperties (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_dotEffect (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getMasterVehID (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.speedInfo (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.showSplashHitEffect (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onExtraHitted (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_health (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_enhancements (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.showCollisionEffect (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.startGUIVisual (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getSpeed (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_engineMode (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getStunInfo (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.isPlayerTeam (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.reload (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_publicInfo (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_perks (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_vehPostProgression (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.showRammingEffect (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.isMainMultiGun (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_damageStickers (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.collideSegmentExt (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onVehiclePickup (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.label (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getDescr (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_setupsIndexes (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.twinGunIndexes (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_setups (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.addModel (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onStaticCollision (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getVseContextInstance (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_stunInfo (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.respawnVehicle (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_burnoutLevel (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_disabledSwitches (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_isCrewActive (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_wheelsScroll (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.turnoffThrottle (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.isTurretDetached (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getMatinfo (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getAimParams (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getExtraHitPoint (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onEnterWorld (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.maxHealth (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_isStrafing (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.delModel (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getServerGunAngles (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.hasMovingFlags (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.isAlive (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.stopVisual (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.removeCameraCollider (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.showShooting (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.startVisual (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.dualGunIndex (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onArenaDestroyed (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onPushed (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.isOnFire (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_steeringAngles (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onHealthChanged (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.updateStunInfo (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_siegeState (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.addCameraCollider (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getGunBurstParams (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.isScout (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.activeGunIndexes (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.isWheeledTech (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.typeCompDescr (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_isHidden (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_wheelsState (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.refreshNationalVoice (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.events (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.updateLaserSight (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.removeEdge (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getBounds (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.battleModifiers (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.drawEdge (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.sound_helpers.Vehicle.isEnteringWorld (Runtime property descriptor)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onLeaveWorld (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.onDestroy (Runtime class dictionary)
- grinch.cgf.sound_helpers.Vehicle - **DECLARES_METHOD** -> grinch.cgf.sound_helpers.Vehicle.getOptionalDevices (Runtime class dictionary)
- grinch.cgf.sound_helpers - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- grinch.cgf.sound_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.cgf.sound_helpers - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch.cgf.sound_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)