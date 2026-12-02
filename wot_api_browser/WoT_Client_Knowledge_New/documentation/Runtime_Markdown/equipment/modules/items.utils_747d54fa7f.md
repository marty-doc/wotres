# items.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.utils
- **Objects:** 185
- **Updated:** 2026-12-02 11:20:19

## Objects

### items.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 84, 
  "attribute_names": [
    "AdditiveBattleBooster", 
    "AmmoIterator", 
    "Any", 
    "CLIENT_VEHICLE_ATTRIBUTE_FACTORS", 
    "CUSTOMIZATION_SLOTS_VEHICLE_PARTS", 
    "Dict", 
    "ExtraShotClipParams", 
    "IS_CLIENT", 
    "ITEM_TYPES", 
    "Iterable", 
    "LOG_ERROR", 
    "MAX_SKILL_LEVEL", 
    "MIN_ROLE_LEVEL", 
    "ResMgr", 
    "StaticOptionalDevice", 
    "Tuple", 
    "VEHICLE_TTC_ASPECTS", 
    "VehicleDescriptor", 
    "VehicleMechanicKey", 
    "_FORMAT_VEH_INFO_STRING_REXP", 
    "_VEH_INFO_STRING_CONVERTERS", 
    "_comparableFactors", 
    "_compareFactors", 
    "_generateTankman", 
    "_isFactor", 
    "_makeDefaultVehicleFactors", 
    "_replaceMissingTankmenWithDefaultOnes", 
    "_sumCrewLevelIncrease", 
    "_updateDualAccuracyCoolingDelay", 
    "absolute_import", 
    "basestring", 
    "commanderTutorXpBonusFactorForCrew", 
    "component_constants", 
    "copy", 
    "division", 
    "formatVehicleInfoString", 
    "generateDefaultCrew", 
    "getChassisRotationSpeed", 
    "getCircularVisionRadius", 
    "getClientInvisibility", 
    "getClipReloadTime", 
    "getClipTimeBetweenShots", 
    "getCrewAffectedFactors", 
    "getDefaultGlossTexture", 
    "getDifferVehiclePartNames", 
    "getDualGunReloadTime", 
    "getEditorOnlySection", 
    "getExtraReloadTime", 
    "getFirstReloadTime", 
    "getGunAimingTime", 
    "getGunRotationSpeed", 
    "getInvisibility", 
    "getItemDescrByCompactDescr", 
    "getRadioDistance", 
    "getReloadTime", 
    "getSkillsConfig", 
    "getTurretRotationSpeed", 
    "getTurretRotationSpeedFactor", 
    "getTwinGunReloadTime", 
    "getVehicleDescriptorWithoutMechanic", 
    "getVehicleDescriptorWithoutMechanics", 
    "getVehicleShotSpeedByFactors", 
    "isItemWithCompactDescrExist", 
    "isclose", 
    "lmap", 
    "long", 
    "makeDefaultClientVehicleAttributeFactors", 
    "partial", 
    "re", 
    "sub", 
    "tankmen", 
    "updateAttrFactorsWithSplit", 
    "updateVehicleAttrFactors", 
    "vehicleAttributeFactors", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### items.utils.AdditiveBattleBooster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readLevelConfig", 
    "_updateVehicleAttrFactorsImpl"
  ], 
  "bases": [
    "items.artefacts.DynamicEquipment"
  ]
}

### items.utils.AdditiveBattleBooster._readLevelConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.AdditiveBattleBooster"
}

### items.utils.AdditiveBattleBooster._updateVehicleAttrFactorsImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, levelParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.AdditiveBattleBooster"
}

### items.utils.AmmoIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.utils.AmmoIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.AmmoIterator"
}

### items.utils.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.Dict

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
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### items.utils.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.Dict"
}

### items.utils.ExtraShotClipParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "extraReloadTime", 
    "getDefaultMechanicsMiscAttributes", 
    "isActiveMechanics", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### items.utils.ExtraShotClipParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.ExtraShotClipParams"
}

### items.utils.ExtraShotClipParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.ExtraShotClipParams"
}

### items.utils.ExtraShotClipParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.ExtraShotClipParams"
}

**Additional Topics:** XML and Game Configuration

### items.utils.ExtraShotClipParams.isActiveMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.ExtraShotClipParams"
}

### items.utils.ExtraShotClipParams.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.ExtraShotClipParams"
}

**Additional Topics:** Vehicles

### items.utils.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### items.utils.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### items.utils.Iterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

### items.utils.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.Iterable"
}

### items.utils.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills

### items.utils.MIN_ROLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### items.utils.StaticOptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_factors", 
    "_readConfig", 
    "_readFactorsFromConfig", 
    "defineAttrsDict", 
    "factorsContainCrewLevelIncrease", 
    "getFactorValue", 
    "updateVehicleDescrAttrs"
  ], 
  "bases": [
    "items.artefacts.OptionalDevice"
  ]
}

### items.utils.StaticOptionalDevice._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.StaticOptionalDevice"
}

### items.utils.StaticOptionalDevice._readFactorsFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.StaticOptionalDevice"
}

### items.utils.StaticOptionalDevice.defineAttrsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, modulePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.StaticOptionalDevice"
}

### items.utils.StaticOptionalDevice.factorsContainCrewLevelIncrease

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.StaticOptionalDevice"
}

### items.utils.StaticOptionalDevice.getFactorValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.StaticOptionalDevice"
}

### items.utils.StaticOptionalDevice.updateVehicleDescrAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.StaticOptionalDevice"
}

**Additional Topics:** Vehicles

### items.utils.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.utils.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.Tuple"
}

### items.utils.VEHICLE_TTC_ASPECTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "RANGE", 
    "WHEN_MOVING", 
    "WHEN_SIEGE", 
    "WHEN_STILL"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### items.utils.VehicleDescriptor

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

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevicesLayouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__computeWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Visual Effects, Python API and Object Model, Vehicle Physics and Movement

### items.utils.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Localization and Text, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__installGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.utils.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turrets, chassis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hullDescr, callable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Client-Server Communication, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunShotPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.utils.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, XML and Game Configuration, Python API and Object Model

### items.utils.VehicleDescriptor._rebuildOptDevSlotsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor._updateSupplySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.activeGunShotIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.activeGunShotPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.activeTurretPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.utils.VehicleDescriptor.applyDescrModifyAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.applyModificationsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.applyOptDevFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.utils.VehicleDescriptor.boundingRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.chassisCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.utils.VehicleDescriptor.clipReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.computeBaseInvisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewFactor, camouflageId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Detection and Visibility, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.customRoleSlotTypeId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.defaultMaxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Damage and Destruction, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.getComponentsByType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.utils.VehicleDescriptor.getCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.getDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.getHitTesterManagers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.getMaxRepairCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.getModificationsFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.getOptDevSupplySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.getPostProgressionDynAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Progression and Economy, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.getPostProgressionModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Progression and Economy, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.getShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.getSlotPrefabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.gunReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.utils.VehicleDescriptor.hasAutoSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.hasBurnout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.hasBurst

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.hasCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.hasDualAccuracy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.hasHydraulicChassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.utils.VehicleDescriptor.hasRocketAcceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.utils.VehicleDescriptor.hasSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.utils.VehicleDescriptor.hasStagedJetBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.hasTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.hasTurboshaftEngine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.hasWheeledDash

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.installComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.utils.VehicleDescriptor.installCustomRoleSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.installEnhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.installModifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.installOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.installOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.utils.VehicleDescriptor.installTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.utils.VehicleDescriptor.isAutoShootGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.isDualgunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.isHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.isPitchHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.utils.VehicleDescriptor.isTwinGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.isUnlimitedClipVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.isWheeledOnMoveRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.isWheeledOnSpotRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.isWheeledVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.isYawHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.iterOptDevsWithSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.keepPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Damage and Destruction, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.maxHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.mayInstallComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### items.utils.VehicleDescriptor.mayInstallOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.mayInstallOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.utils.VehicleDescriptor.mayInstallTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, XML and Game Configuration

### items.utils.VehicleDescriptor.maySwapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.utils.VehicleDescriptor.minHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.modifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.objectSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.prerequisites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.rebuildAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.removeOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.utils.VehicleDescriptor.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.rollingFriction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### items.utils.VehicleDescriptor.setCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, camouflageID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicle Customization, Vehicles, Detection and Visibility, Python API and Object Model

### items.utils.VehicleDescriptor.setPlayerEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, emblemID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.setPlayerInscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, inscriptionID, startTime, durationDays, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Customization, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.shootExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Localization and Text, Python API and Object Model, XML and Game Configuration

### items.utils.VehicleDescriptor.swapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### items.utils.VehicleMechanicKey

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

**Additional Topics:** Vehicles

### items.utils.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.utils.VehicleMechanicKey"
}

**Additional Topics:** Vehicles

### items.utils._comparableFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (original, changed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils._compareFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (original, changed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils._generateTankman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, roles, level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.utils._isFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils._makeDefaultVehicleFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sample)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.utils._replaceMissingTankmenWithDefaultOnes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.utils._sumCrewLevelIncrease

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eqs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills

### items.utils._updateDualAccuracyCoolingDelay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, attr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Timers and Scheduling

### items.utils.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### items.utils.commanderTutorXpBonusFactorForCrew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crew, ammo, vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills

### items.utils.formatVehicleInfoString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fmtStr, descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.utils.generateDefaultCrew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills

### items.utils.getChassisRotationSpeed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.utils.getCircularVisionRadius

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.getClientInvisibility

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, vehicle, camouflageFactor, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Detection and Visibility

### items.utils.getClipReloadTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.getClipTimeBetweenShots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.getCrewAffectedFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, crewCompactDescrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills

### items.utils.getDefaultGlossTexture

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Graphics and Rendering

### items.utils.getDifferVehiclePartNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (newVehDescr, oldVehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.utils.getDualGunReloadTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns

### items.utils.getEditorOnlySection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items.utils.getExtraReloadTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### items.utils.getFirstReloadTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.getGunAimingTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy

### items.utils.getGunRotationSpeed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns, Vehicle Physics and Movement

### items.utils.getInvisibility

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors, baseInvisibility, isMoving)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility

### items.utils.getItemDescrByCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.getRadioDistance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.getReloadTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.getSkillsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Resources and Configuration

### items.utils.getTurretRotationSpeed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns, Vehicle Physics and Movement

### items.utils.getTurretRotationSpeedFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns, Vehicle Physics and Movement

### items.utils.getTwinGunReloadTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns

### items.utils.getVehicleDescriptorWithoutMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDescr, mechanicToDrop)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.getVehicleDescriptorWithoutMechanics

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDescr, mechanicsToDrop)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Python API and Object Model, XML and Game Configuration

### items.utils.getVehicleShotSpeedByFactors

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.utils.isItemWithCompactDescrExist

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.isclose

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Maps and Environment

### items.utils.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### items.utils.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.long"
}

### items.utils.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.utils.long"
}

### items.utils.makeDefaultClientVehicleAttributeFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicles, XML and Game Configuration

### items.utils.partial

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

### items.utils.sub

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

sub(a, b) -- Same as a - b.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.updateAttrFactorsWithSplit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.utils.updateVehicleAttrFactors

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.utils.vehicleAttributeFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, XML and Game Configuration

### items.utils.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### items.utils.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- items.utils.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.utils.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.utils.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.utils.Dict - **DECLARES_METHOD** -> items.utils.Dict._gorg (Runtime class dictionary)
- items.utils.VehicleDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.installTurret (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.hasBurst (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.getShot (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.maxHealth (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.installComponent (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.modifications (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.objectSlots (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.getCost (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.installModifications (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.role (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.hasTag (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.prerequisites (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.getDevices (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- items.utils.VehicleDescriptor - **DECLARES_METHOD** -> items.utils.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- items.utils.VehicleDescriptor - **DECLARES_PROPERTY** -> items.utils.VehicleDescriptor.hasCharge (Runtime property descriptor)
- items.utils.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.utils - **IMPORTS** -> copy (Runtime module namespace reference)
- items.utils.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.utils.Tuple - **DECLARES_METHOD** -> items.utils.Tuple._gorg (Runtime class dictionary)
- items.utils.ExtraShotClipParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- items.utils.ExtraShotClipParams - **DECLARES_METHOD** -> items.utils.ExtraShotClipParams.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.utils.ExtraShotClipParams - **DECLARES_METHOD** -> items.utils.ExtraShotClipParams.isActiveMechanics (Runtime class dictionary)
- items.utils.ExtraShotClipParams - **DECLARES_METHOD** -> items.utils.ExtraShotClipParams._applyMechanicsAttrs (Runtime class dictionary)
- items.utils.ExtraShotClipParams - **DECLARES_METHOD** -> items.utils.ExtraShotClipParams._readMechanicsParams (Runtime class dictionary)
- items.utils.ExtraShotClipParams - **DECLARES_METHOD** -> items.utils.ExtraShotClipParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- items.utils.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.utils.long - **DECLARES_METHOD** -> items.utils.long.conjugate (Runtime class dictionary)
- items.utils.long - **DECLARES_METHOD** -> items.utils.long.bit_length (Runtime class dictionary)
- items.utils.AdditiveBattleBooster - **INHERITS** -> items.artefacts.DynamicEquipment (Runtime class __bases__)
- items.utils.AdditiveBattleBooster - **DECLARES_METHOD** -> items.utils.AdditiveBattleBooster._updateVehicleAttrFactorsImpl (Runtime class dictionary)
- items.utils.AdditiveBattleBooster - **DECLARES_METHOD** -> items.utils.AdditiveBattleBooster._readLevelConfig (Runtime class dictionary)
- items.utils - **IMPORTS** -> re (Runtime module namespace reference)
- items.utils.StaticOptionalDevice - **INHERITS** -> items.artefacts.OptionalDevice (Runtime class __bases__)
- items.utils.StaticOptionalDevice - **DECLARES_METHOD** -> items.utils.StaticOptionalDevice.updateVehicleDescrAttrs (Runtime class dictionary)
- items.utils.StaticOptionalDevice - **DECLARES_METHOD** -> items.utils.StaticOptionalDevice.getFactorValue (Runtime class dictionary)
- items.utils.StaticOptionalDevice - **DECLARES_METHOD** -> items.utils.StaticOptionalDevice.defineAttrsDict (Runtime class dictionary)
- items.utils.StaticOptionalDevice - **DECLARES_METHOD** -> items.utils.StaticOptionalDevice._readConfig (Runtime class dictionary)
- items.utils.StaticOptionalDevice - **DECLARES_METHOD** -> items.utils.StaticOptionalDevice.factorsContainCrewLevelIncrease (Runtime class dictionary)
- items.utils.StaticOptionalDevice - **DECLARES_METHOD** -> items.utils.StaticOptionalDevice._readFactorsFromConfig (Runtime class dictionary)
- items.utils.AmmoIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.utils.AmmoIterator - **DECLARES_METHOD** -> items.utils.AmmoIterator.next (Runtime class dictionary)
- items.utils - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.utils.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- items.utils.VehicleMechanicKey - **DECLARES_PROPERTY** -> items.utils.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- items.utils - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- items.utils - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.utils - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- items.utils - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- items.utils.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- items.utils.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- items.utils.Iterable - **DECLARES_METHOD** -> items.utils.Iterable._gorg (Runtime class dictionary)