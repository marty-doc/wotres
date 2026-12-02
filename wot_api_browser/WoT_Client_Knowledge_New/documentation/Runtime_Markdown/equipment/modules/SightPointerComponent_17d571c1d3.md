# SightPointerComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/SightPointerComponent
- **Objects:** 175
- **Updated:** 2026-12-02 10:57:04

## Objects

### SightPointerComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/SightPointerComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicCommandsComponent", 
    "IMechanicCommandsEvents", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "ReprInjector", 
    "SIGHT_POINTER_COMMON_CONSTANTS", 
    "SIGHT_POINTER_STATE", 
    "SightPointerComponent", 
    "SightPointerState", 
    "VehicleDescriptor", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createSightPointerStatesEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.IMechanicCommandsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "commandsEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.IMechanicCommandsComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### SightPointerComponent.IMechanicCommandsEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### SightPointerComponent.IMechanicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.IMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.IMechanicState"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.IMechanicStatesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMechanicState", 
    "statesEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.IMechanicStatesComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.IMechanicStatesComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### SightPointerComponent.IMechanicStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### SightPointerComponent.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.ReprInjector"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.ReprInjector"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SIGHT_POINTER_COMMON_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ANIMATION_DELAY", 
    "MIN_ACTIVE_DURATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SIGHT_POINTER_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DISABLED", 
    "PREPARING", 
    "READY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SIGHT_POINTER_STATE._member_type_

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
  "owner_class": "SightPointerComponent.SIGHT_POINTER_STATE"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### SightPointerComponent.SightPointerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_SightPointerComponent__applyComponentParams", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "alternateOnState", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "onDestroy", 
    "set_abilityInfo", 
    "set_status", 
    "statesEvents", 
    "tryActivate", 
    "tryDeactivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent._SightPointerComponent__applyComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent.alternateOnState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### SightPointerComponent.SightPointerComponent.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent.set_abilityInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent.set_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### SightPointerComponent.SightPointerComponent.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent.tryDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerComponent.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.SightPointerComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.SightPointerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "canUseAbility", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "SightPointerComponent.SightPointerState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerState.canUseAbility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerState"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.SightPointerState"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.SightPointerState"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.SightPointerState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.SightPointerState"
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 143, 
  "attribute_names": [
    "_VehicleDescriptor__activeGunShotIdx", 
    "_VehicleDescriptor__activeGunShotPosition", 
    "_VehicleDescriptor__activeTurretPos", 
    "_VehicleDescriptor__applyExternalData", 
    "_VehicleDescriptor__boundingRadius", 
    "_VehicleDescriptor__checkCompatibilityWithOptDevices", 
    "_VehicleDescriptor__computeWeight", 
    "_VehicleDescriptor__getChassisEffectNames", 
    "_VehicleDescriptor__getExtDataValue", 
    "_VehicleDescriptor__getIsHullAimingAvailable", 
    "_VehicleDescriptor__get_boundingRadius", 
    "_VehicleDescriptor__initFromCompactDescr", 
    "_VehicleDescriptor__installGun", 
    "_VehicleDescriptor__recoveryOriginalComponents", 
    "_VehicleDescriptor__selectBestHull", 
    "_VehicleDescriptor__selectTurretForGun", 
    "_VehicleDescriptor__setHullAndCall", 
    "_VehicleDescriptor__set_activeGunShotIndex", 
    "_VehicleDescriptor__set_activeGunShotPosition", 
    "_VehicleDescriptor__set_activeTurretPos", 
    "_VehicleDescriptor__updateAttributes", 
    "_customRoleSlotTypeId", 
    "_defaultMaxHealth", 
    "_maxHealth", 
    "_modifications", 
    "_optDevSlotsMap", 
    "_rebuildOptDevSlotsMap", 
    "_updateSupplySlots", 
    "activeGunShotIndex", 
    "activeGunShotPosition", 
    "activeTurretPosition", 
    "applyDescrModifyAttrs", 
    "applyModificationsAttrs", 
    "applyOptDevFactorsForAspect", 
    "applyOptionalDevicesMiscAttrs", 
    "battleModifiers", 
    "boundingRadius", 
    "camouflages", 
    "chassis", 
    "chassisCfg", 
    "clipReloadExtraName", 
    "computeBaseInvisibility", 
    "customRoleSlotTypeId", 
    "defaultMaxHealth", 
    "descrModifyAttrsApplied", 
    "engine", 
    "enhancements", 
    "extras", 
    "extrasDict", 
    "fuelTank", 
    "getComponentsByType", 
    "getCost", 
    "getDevices", 
    "getHitTesterManagers", 
    "getMaxRepairCost", 
    "getModificationsFilter", 
    "getOptDevSupplySlot", 
    "getPostProgressionDynAttrs", 
    "getPostProgressionModifications", 
    "getShot", 
    "getSlotPrefabs", 
    "gun", 
    "gunInstallations", 
    "gunReloadExtraName", 
    "hasAutoSiegeMode", 
    "hasBurnout", 
    "hasBurst", 
    "hasCharge", 
    "hasDualAccuracy", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTag", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "hull", 
    "installComponent", 
    "installCustomRoleSlot", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "isAutoShootGunVehicle", 
    "isDualgunVehicle", 
    "isHullAimingAvailable", 
    "isPitchHullAimingAvailable", 
    "isTrackWithinTrack", 
    "isTwinGunVehicle", 
    "isUnlimitedClipVehicle", 
    "isWheeledOnMoveRotation", 
    "isWheeledOnSpotRotation", 
    "isWheeledVehicle", 
    "isYawHullAimingAvailable", 
    "iterOptDevsWithSlots", 
    "keepPrereqs", 
    "level", 
    "makeCompactDescr", 
    "maxHealth", 
    "maxHullAimingPitch", 
    "mayInstallComponent", 
    "mayInstallOptDevsSequence", 
    "mayInstallOptionalDevice", 
    "mayInstallTurret", 
    "maySwapOptionalDevice", 
    "mechanicsParams", 
    "minHullAimingPitch", 
    "miscAttrs", 
    "modifications", 
    "name", 
    "objectSlots", 
    "observerPosOnChassis", 
    "observerPosOnTurret", 
    "onSiegeStateChanged", 
    "optionalDevices", 
    "physics", 
    "playerEmblems", 
    "playerInscriptions", 
    "prerequisites", 
    "radio", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "role", 
    "rollingFriction", 
    "setCamouflage", 
    "setPlayerEmblem", 
    "setPlayerInscription", 
    "shootExtraName", 
    "shot", 
    "supplySlots", 
    "swapOptionalDevice", 
    "turret", 
    "turrets", 
    "type", 
    "visibilityCheckPoints", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevicesLayouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__computeWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Visual Effects, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Localization and Text

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__installGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turrets, chassis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hullDescr, callable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Client-Server Communication, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunShotPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, XML and Game Configuration, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor._rebuildOptDevSlotsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor._updateSupplySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.activeGunShotIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.activeGunShotPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.activeTurretPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.applyDescrModifyAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.applyModificationsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.applyOptDevFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### SightPointerComponent.VehicleDescriptor.boundingRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.chassisCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.clipReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.computeBaseInvisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewFactor, camouflageId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Detection and Visibility, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor.customRoleSlotTypeId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.defaultMaxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Damage and Destruction, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor.getComponentsByType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.getCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.getDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.getHitTesterManagers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.getMaxRepairCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.getModificationsFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.getOptDevSupplySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.getPostProgressionDynAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Progression and Economy

### SightPointerComponent.VehicleDescriptor.getPostProgressionModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Progression and Economy

### SightPointerComponent.VehicleDescriptor.getShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.getSlotPrefabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.gunReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.hasAutoSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor.hasBurnout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.hasBurst

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.hasCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.hasDualAccuracy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor.hasHydraulicChassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.hasRocketAcceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.hasSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.hasStagedJetBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.hasTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.hasTurboshaftEngine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.hasWheeledDash

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.installComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.installCustomRoleSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.installEnhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.installModifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.installOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.installOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### SightPointerComponent.VehicleDescriptor.installTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.isAutoShootGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.isDualgunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.isHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor.isPitchHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.isTwinGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.isUnlimitedClipVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.isWheeledOnMoveRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.isWheeledOnSpotRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.isWheeledVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.isYawHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor.iterOptDevsWithSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.keepPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Damage and Destruction, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor.maxHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor.mayInstallComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.mayInstallOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.mayInstallOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### SightPointerComponent.VehicleDescriptor.mayInstallTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.maySwapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### SightPointerComponent.VehicleDescriptor.minHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor.modifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.objectSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.prerequisites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.rebuildAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.removeOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### SightPointerComponent.VehicleDescriptor.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.rollingFriction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.setCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, camouflageID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicle Customization, Vehicles, Detection and Visibility, Entities and Components

### SightPointerComponent.VehicleDescriptor.setPlayerEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, emblemID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### SightPointerComponent.VehicleDescriptor.setPlayerInscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, inscriptionID, startTime, durationDays, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, User Interface

### SightPointerComponent.VehicleDescriptor.shootExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Localization and Text

### SightPointerComponent.VehicleDescriptor.swapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### SightPointerComponent.VehicleDynamicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Platform and System Integration

### SightPointerComponent.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleMechanicCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVATE", 
    "ALTERNATIVE_ACTIVATE", 
    "CANCELLED", 
    "DEACTIVATE", 
    "MANUAL_RELOAD", 
    "PREPARING", 
    "SWITCH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "SightPointerComponent.VehicleMechanicCommand"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleMechanicKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SightPointerComponent.VehicleMechanicKey"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SightPointerComponent.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### SightPointerComponent.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### SightPointerComponent.createSightPointerStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### SightPointerComponent.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

## Relationships

- SightPointerComponent.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SightPointerComponent.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SightPointerComponent.ReprInjector - **DECLARES_METHOD** -> SightPointerComponent.ReprInjector.simple (Runtime class dictionary)
- SightPointerComponent.ReprInjector - **DECLARES_METHOD** -> SightPointerComponent.ReprInjector.withParent (Runtime class dictionary)
- SightPointerComponent.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- SightPointerComponent.VehicleMechanicCommand - **DECLARES_METHOD** -> SightPointerComponent.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- SightPointerComponent.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SightPointerComponent.IMechanicState - **DECLARES_METHOD** -> SightPointerComponent.IMechanicState.isTransition (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- SightPointerComponent.SightPointerComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- SightPointerComponent.SightPointerComponent - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- SightPointerComponent.SightPointerComponent - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- SightPointerComponent.SightPointerComponent - **DECLARES_METHOD** -> SightPointerComponent.SightPointerComponent.alternateOnState (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **DECLARES_PROPERTY** -> SightPointerComponent.SightPointerComponent.statesEvents (Runtime property descriptor)
- SightPointerComponent.SightPointerComponent - **DECLARES_METHOD** -> SightPointerComponent.SightPointerComponent.tryActivate (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **DECLARES_METHOD** -> SightPointerComponent.SightPointerComponent.set_status (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **DECLARES_METHOD** -> SightPointerComponent.SightPointerComponent._collectComponentParams (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **DECLARES_PROPERTY** -> SightPointerComponent.SightPointerComponent.commandsEvents (Runtime property descriptor)
- SightPointerComponent.SightPointerComponent - **DECLARES_METHOD** -> SightPointerComponent.SightPointerComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **DECLARES_METHOD** -> SightPointerComponent.SightPointerComponent._SightPointerComponent__applyComponentParams (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **DECLARES_METHOD** -> SightPointerComponent.SightPointerComponent.set_abilityInfo (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **DECLARES_METHOD** -> SightPointerComponent.SightPointerComponent._onAppearanceReady (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **DECLARES_METHOD** -> SightPointerComponent.SightPointerComponent.tryDeactivate (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **DECLARES_METHOD** -> SightPointerComponent.SightPointerComponent.getMechanicState (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **DECLARES_METHOD** -> SightPointerComponent.SightPointerComponent.onDestroy (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **DECLARES_METHOD** -> SightPointerComponent.SightPointerComponent.getComponentParams (Runtime class dictionary)
- SightPointerComponent.SightPointerComponent - **DECLARES_PROPERTY** -> SightPointerComponent.SightPointerComponent.vehicleMechanicKey (Runtime property descriptor)
- SightPointerComponent.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- SightPointerComponent.VehicleMechanicKey - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.installTurret (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.hasBurst (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.getShot (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.maxHealth (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.installComponent (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.modifications (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.objectSlots (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.getCost (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.installModifications (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.role (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.hasTag (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.prerequisites (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.getDevices (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- SightPointerComponent.VehicleDescriptor - **DECLARES_METHOD** -> SightPointerComponent.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- SightPointerComponent.VehicleDescriptor - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDescriptor.hasCharge (Runtime property descriptor)
- SightPointerComponent.IMechanicCommandsEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- SightPointerComponent.IMechanicCommandsEvents - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic (Runtime class __bases__)
- SightPointerComponent.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- SightPointerComponent.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- SightPointerComponent.SIGHT_POINTER_STATE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- SightPointerComponent.SIGHT_POINTER_STATE - **DECLARES_METHOD** -> SightPointerComponent.SIGHT_POINTER_STATE._member_type_ (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SightPointerComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- SightPointerComponent.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- SightPointerComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- SightPointerComponent.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_PROPERTY** -> SightPointerComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- SightPointerComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SightPointerComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- SightPointerComponent.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SightPointerComponent.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> SightPointerComponent.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- SightPointerComponent.SightPointerState - **INHERITS** -> SightPointerComponent.SightPointerState (Runtime class __bases__)
- SightPointerComponent.SightPointerState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- SightPointerComponent.SightPointerState - **DECLARES_PROPERTY** -> SightPointerComponent.SightPointerState.timeLeft (Runtime property descriptor)
- SightPointerComponent.SightPointerState - **DECLARES_METHOD** -> SightPointerComponent.SightPointerState.isTransition (Runtime class dictionary)
- SightPointerComponent.SightPointerState - **DECLARES_METHOD** -> SightPointerComponent.SightPointerState.canUseAbility (Runtime class dictionary)
- SightPointerComponent.SightPointerState - **DECLARES_PROPERTY** -> SightPointerComponent.SightPointerState.progress (Runtime property descriptor)
- SightPointerComponent.SIGHT_POINTER_COMMON_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SightPointerComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- SightPointerComponent.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SightPointerComponent.IMechanicStatesComponent - **DECLARES_PROPERTY** -> SightPointerComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- SightPointerComponent.IMechanicStatesComponent - **DECLARES_METHOD** -> SightPointerComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- SightPointerComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- SightPointerComponent.IMechanicStatesEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- SightPointerComponent.IMechanicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)