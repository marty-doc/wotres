# cgf_components.vehicle_components.nitro

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cgf_components.vehicle_components.nitro
- **Objects:** 191
- **Updated:** 2026-12-02 10:57:56

## Objects

### cgf_components.vehicle_components.nitro

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/vehicle_components/nitro.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "CustomEffectManager", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "NITRO_COUNT_KEY", 
    "NitroExhaustEffect", 
    "VariableStorageComponent", 
    "Vehicle", 
    "VehicleNitroExhaustEffectComponent", 
    "VehicleNitroExhaustEffectComponentSystem", 
    "absolute_import", 
    "enum", 
    "logger", 
    "logging", 
    "registerComponent", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_components.nitro.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_components.nitro.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_CustomEffectManager__correctWaterNodes", 
    "_CustomEffectManager__createChassisCenterNodes", 
    "_CustomEffectManager__getScrollParams", 
    "_DRAW_ORDER_IDX", 
    "_LEFT_TRACK", 
    "_RIGHT_TRACK", 
    "activate", 
    "deactivate", 
    "destroy", 
    "disableDefaultSelectors", 
    "disableSelectors", 
    "domain", 
    "enable", 
    "enableSelectors", 
    "getParameter", 
    "onGearUp", 
    "remapNode", 
    "scheduleResetForEffect", 
    "setVehicle", 
    "setWheelsData", 
    "update", 
    "userVisible", 
    "variables", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.vehicle_components.nitro.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager._CustomEffectManager__getScrollParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, User Interface

### cgf_components.vehicle_components.nitro.CustomEffectManager.disableDefaultSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, disableChassis, disableHull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.disableSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.enableSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.onGearUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.remapNode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.scheduleResetForEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, varName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Timers and Scheduling

### cgf_components.vehicle_components.nitro.CustomEffectManager.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.setWheelsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor, wheelsAnimator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wheelsAnimator, engineState, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.CustomEffectManager.variables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.NITRO_COUNT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicle/nitro/count

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.NitroExhaustEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BR_NITRO", 
    "FORSAGE_DIESEL", 
    "FORSAGE_GAS", 
    "NO_NITRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.NitroExhaustEffect._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.NitroExhaustEffect"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Localization and Text

### cgf_components.vehicle_components.nitro.VariableStorageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVarVal", 
    "modify"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.VariableStorageComponent.getVarVal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.VariableStorageComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.VariableStorageComponent.modify

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.VariableStorageComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Timers and Scheduling

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

### cgf_components.vehicle_components.nitro.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.nitro.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.nitro.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.nitro.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Controls and Input

### cgf_components.vehicle_components.nitro.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### cgf_components.vehicle_components.nitro.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Timers and Scheduling

### cgf_components.vehicle_components.nitro.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.nitro.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### cgf_components.vehicle_components.nitro.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, User Interface

### cgf_components.vehicle_components.nitro.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, User Interface

### cgf_components.vehicle_components.nitro.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.nitro.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.nitro.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "category", 
    "clear", 
    "destroy", 
    "domain", 
    "editorTitle", 
    "effect", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, User Interface

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehGO, effectMgrGo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EffectMgrAccess", 
    "NitroActivated", 
    "NitroDeactivated", 
    "NitroRemoved", 
    "Reactions", 
    "VehicleVarAccess", 
    "_changeAppliedNitroCount", 
    "_isVehicleValid", 
    "_onNitroActivated", 
    "_onNitroDeactivated", 
    "_setNitroEffect", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._changeAppliedNitroCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehGo, varStorage, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._isVehicleValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._onNitroActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, component, vehVarAccess, effectMgrAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._onNitroDeactivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, component, vehVarAccess, effectMgrAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._setNitroEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (effectMgr, nitro)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### cgf_components.vehicle_components.nitro.logger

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

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics, Vehicles

### cgf_components.vehicle_components.nitro.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

## Relationships

- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent.clear (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent.initialize (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponent.destroy (Runtime class dictionary)
- cgf_components.vehicle_components.nitro - **IMPORTS** -> enum (Runtime module namespace reference)
- cgf_components.vehicle_components.nitro - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.CustomEffectManager.variables (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.enable (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.enableSelectors (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.setWheelsData (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.setVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.disableSelectors (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.update (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.deactivate (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.getParameter (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.onGearUp (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.remapNode (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.destroy (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.activate (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.CustomEffectManager - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.ComponentProperty.index (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.ComponentProperty.name (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.ComponentProperty - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.VariableStorageComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.VariableStorageComponent - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.VariableStorageComponent.modify (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VariableStorageComponent - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.VariableStorageComponent.getVarVal (Runtime class dictionary)
- cgf_components.vehicle_components.nitro - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.vehicle_components.nitro.NitroExhaustEffect - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.NitroExhaustEffect - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.NitroExhaustEffect._member_type_ (Runtime class dictionary)
- cgf_components.vehicle_components.nitro - **IMPORTS** -> typing (Runtime module namespace reference)
- cgf_components.vehicle_components.nitro.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.show (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_health (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.reload (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.label (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.addModel (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.delModel (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.isScout (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.events (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.nitro.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.Vehicle.getOptionalDevices (Runtime class dictionary)
- cgf_components.vehicle_components.nitro - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._setNitroEffect (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._onNitroDeactivated (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._onNitroActivated (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem.update (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._changeAppliedNitroCount (Runtime class dictionary)
- cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.vehicle_components.nitro.VehicleNitroExhaustEffectComponentSystem._isVehicleValid (Runtime class dictionary)